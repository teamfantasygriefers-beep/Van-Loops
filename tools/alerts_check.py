#!/usr/bin/env python3
"""Loops availability alerts for the GitHub site.

Reads active watches from Supabase (service role key, from a GitHub secret), checks Recreation.gov's
public month-availability endpoint for each campground, and emails the watch's owner when a site
newly opens for the nights they asked for. It only READS availability: it never signs in to
Recreation.gov, never books and never adds anything to a cart.

Env (GitHub secrets / vars; nothing is printed):
  SUPABASE_SERVICE_ROLE_KEY   required, else the run is skipped (exit 0)
  SUPABASE_URL                optional; defaults to the URL in the site's public config (index.html)
  RESEND_API_KEY + ALERT_FROM  email through Resend, or
  SMTP_URL (+ ALERT_FROM)     smtp[s]://user:password@host:port
  With no email settings, the run logs what it would have sent.
  VAPID_PRIVATE_KEY           optional; also send alerts as push notifications to devices that turned
                              them on (make it at /push-keys/; needs push.sql and the pywebpush package)
  ALERTS_DRY_RUN=1            check and log, but don't email or write back
"""
import datetime as dt
import json
import os
import re
import smtplib
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://teamfantasygriefers-beep.github.io/Van-Loops/"
RG_MONTH = "https://www.recreation.gov/api/camps/availability/campground/{id}/month?start_date={y:04d}-{m:02d}-01T00%3A00%3A00.000Z"
UA = "Mozilla/5.0 (compatible; LoopsAlerts/1.0; +https://teamfantasygriefers-beep.github.io/Van-Loops/)"
# Supabase refuses secret keys from anything that looks like a browser, so its calls use a plain agent.
DB_UA = "LoopsAlerts/1.0 (python-urllib; server)"
PACE_S = 1.5            # pause between Recreation.gov requests
MAX_FETCH = 240         # month requests per run
MIN_GAP_H = 6           # at most one email per watch per 6 hours
MAX_SITES_IN_MAIL = 12


def log(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------- availability matching (pure, tested)
def norm_site(s):
    """'009' -> '9', 'A027' -> 'A27', ' b 5 ' -> 'B5', 'SITE:010' -> '10', '038-039' -> '38-39'."""
    s = re.sub(r"\s+", "", str(s or "")).upper()
    s = re.sub(r"^SITE[:#.\-]?(?=[A-Z]{0,3}\d)", "", s)       # 'SITE:10' -> '10' (how some campgrounds name sites)
    return re.sub(r"(?<![0-9])0+(?=[0-9])", "", s)


def parse_best(texts):
    """Site numbers from review notes like '9, 11, 20-24, A27 and A38' -> {'9','11','20',...,'A27','A38'}."""
    out = set()
    for t in texts or []:
        for tok in re.split(r"[,;/&]|\band\b|\bor\b", str(t)):
            tok = tok.strip()
            m = re.fullmatch(r"([A-Za-z]{0,3})\s*0*(\d{1,4})\s*[-–]\s*\1?\s*0*(\d{1,4})", tok)
            if m and int(m.group(3)) >= int(m.group(2)) and int(m.group(3)) - int(m.group(2)) <= 40:
                for n in range(int(m.group(2)), int(m.group(3)) + 1):
                    out.add(norm_site(m.group(1) + str(n)))
                out.add(norm_site(tok))          # some double sites are named like this ("15-16")
                continue
            m = re.search(r"\b([A-Za-z]{0,3}\s*\d{1,4}[A-Za-z]?)\b", tok)
            if m:
                out.add(norm_site(m.group(1)))
    return out


def day(s):
    return dt.date.fromisoformat(str(s)[:10])


def openings(campsites, first, last, n):
    """Sites open for n nights in a row starting any day in [first, last].

    campsites: the 'campsites' dict of Recreation.gov month responses, merged across months.
    Returns [(site_id, site_name, loop, start_date_iso)], one entry per site (earliest start)."""
    out = []
    first, last = day(first), day(last)
    if last < first or n < 1:
        return out
    for sid, cs in campsites.items():
        av = {k[:10]: v for k, v in (cs.get("availabilities") or {}).items()}
        d = first
        while d <= last:
            if all(av.get((d + dt.timedelta(i)).isoformat()) == "Available" for i in range(n)):
                out.append((str(sid), str(cs.get("site") or sid), str(cs.get("loop") or ""), d.isoformat()))
                break
            d += dt.timedelta(1)
    return out


def months_for(first, last, n):
    a, b = day(first), day(last) + dt.timedelta(max(n, 1))
    y, m, out = a.year, a.month, []
    while (y, m) <= (b.year, b.month):
        out.append((y, m))
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return out


def checks_for(w):
    """The Recreation.gov checks a watch needs (the site stores them in spec.checks)."""
    spec = w.get("spec") or {}
    ch = [c for c in (spec.get("checks") or []) if c.get("rec") and c.get("first") and c.get("last") and c.get("n")]
    if not ch and w.get("recgov_id") and w.get("nights"):
        last = (day(w["to_date"]) - dt.timedelta(int(w["nights"]))).isoformat()
        ch = [{"rec": str(w["recgov_id"]), "name": w.get("name") or "Campground", "first": w["from_date"], "last": last,
               "n": int(w["nights"]), "best": w.get("preferred_sites") or [], "url": w.get("url")}]
    today = dt.date.today()
    keep = []
    for c in ch:
        first = max(day(c["first"]), today)
        if day(c["last"]) >= first:
            keep.append({**c, "first": first.isoformat(), "n": max(1, min(21, int(c["n"])))})
    return keep


def evaluate(w, fetch):
    """All current openings for a watch -> list of dicts; fetch(rec, y, m) returns a month's campsites dict."""
    found = []
    for c in checks_for(w):
        merged = {}
        for (y, m) in months_for(c["first"], c["last"], c["n"]):
            for sid, cs in (fetch(c["rec"], y, m) or {}).items():
                tgt = merged.setdefault(sid, {"site": cs.get("site"), "loop": cs.get("loop"), "availabilities": {}})
                tgt["availabilities"].update(cs.get("availabilities") or {})
        best = parse_best(c.get("best"))
        for sid, site, loop, start in openings(merged, c["first"], c["last"], c["n"]):
            pref = norm_site(site) in best
            if w.get("pref_only") and best and not pref:
                continue
            found.append({"key": f'{c["rec"]}|{sid}|{start}', "rec": c["rec"], "campsite_id": sid, "site": site, "loop": loop,
                          "start": start, "n": c["n"], "name": c.get("name") or "Campground", "stop": c.get("stop") or "", "pref": pref})
    found.sort(key=lambda f: (not f["pref"], f["start"], f["name"], f["site"]))
    return found


# ---------------------------------------------------------------- email
def fmt_day(s):
    d = day(s)
    return d.strftime("%a %b ") + str(d.day)


def compose(w, new, total):
    pref = [f for f in new if f["pref"]]
    head = new[0]
    subj = (f'★ Preferred site open: {head["name"]} site {head["site"]}' if pref else
            (f'Open site: {head["name"]} site {head["site"]}' if len(new) == 1 else
             f'{len(new)} open sites: {head["name"]}' + (f' and {len({f["name"] for f in new}) - 1} more' if len({f["name"] for f in new}) > 1 else "")))
    subj += f' · {fmt_day(head["start"])}'
    rows, text = [], []
    for f in new[:MAX_SITES_IN_MAIL]:
        end = (day(f["start"]) + dt.timedelta(f["n"])).isoformat()
        book = f'https://www.recreation.gov/camping/campsites/{urllib.parse.quote(f["campsite_id"])}'
        camp = f'https://www.recreation.gov/camping/campgrounds/{urllib.parse.quote(f["rec"])}/availability'
        where = f'{f["name"]}' + (f' ({f["stop"]})' if f["stop"] and f["stop"] not in f["name"] else "")
        star = "★ " if f["pref"] else ""
        rows.append(f'<tr><td style="padding:6px 10px 6px 0">{"<b>★ Preferred</b><br>" if f["pref"] else ""}<b>{escape(where)}</b><br>'
                    f'Site {escape(f["site"])}{" · " + escape(f["loop"]) if f["loop"] else ""}<br>{escape(fmt_day(f["start"]))} → {escape(fmt_day(end))} ({f["n"]} night{"s" if f["n"] > 1 else ""})</td>'
                    f'<td style="padding:6px 0"><a href="{book}" style="background:#eab04a;color:#211810;padding:7px 12px;border-radius:7px;text-decoration:none;font-weight:700">Book this site</a><br>'
                    f'<a href="{camp}" style="font-size:13px">All sites</a></td></tr>')
        text.append(f'{star}{where}: site {f["site"]}, {fmt_day(f["start"])} to {fmt_day(end)} ({f["n"]} nights). Book: {book}')
    more = len(new) - MAX_SITES_IN_MAIL
    tok = w.get("unsub_token")
    unsub = f'{SITE}unsubscribe/?t={tok}' if tok else ""
    label = w.get("name") or "your watch"
    html = (f'<div style="font:15px/1.5 system-ui,sans-serif;color:#211810;max-width:560px">'
            f'<h2 style="font-family:Georgia,serif;margin:0 0 6px">{"A preferred site just opened" if pref else "A campsite just opened"}</h2>'
            f'<p style="margin:0 0 10px">For {escape(label)}, {escape(fmt_day(w["from_date"]))} – {escape(fmt_day(w["to_date"]))}. Open sites go fast; book soon.</p>'
            f'<table style="border-collapse:collapse">{"".join(rows)}</table>'
            + (f'<p>And {more} more open site{"s" if more > 1 else ""} on Recreation.gov.</p>' if more > 0 else "")
            + f'<p style="font-size:13px;color:#6b5a45;margin-top:18px">Availability was read from Recreation.gov at {dt.datetime.now(dt.timezone.utc).strftime("%H:%M UTC")} and can change at any moment. Loops never books for you.<br>'
            f'<a href="{SITE}#favs">Manage your watches</a>' + (f' · <a href="{unsub}">Stop alerts for this watch</a>' if unsub else "") + "</p></div>")
    body = (f'{"A preferred site just opened" if pref else "A campsite just opened"} for {label}.\n\n' + "\n".join(text)
            + (f"\n\nAnd {more} more open sites." if more > 0 else "")
            + f"\n\nManage your watches: {SITE}#favs" + (f"\nStop alerts for this watch: {unsub}" if unsub else ""))
    return subj, html, body, unsub


def sender():
    """Pick an email sender from the environment: Resend, SMTP, or None (log only)."""
    frm = os.environ.get("ALERT_FROM", "").strip()
    if os.environ.get("RESEND_API_KEY", "").strip():
        key = os.environ["RESEND_API_KEY"].strip()
        # Resend's shared test sender works without a verified domain (it only delivers to the
        # Resend account's own address). Set ALERT_FROM once a domain is verified.
        frm = frm or "Loops <onboarding@resend.dev>"

        def send_resend(to, subj, html, text, unsub):
            payload = {"from": frm, "to": [to], "subject": subj, "html": html, "text": text}
            if unsub:
                payload["headers"] = {"List-Unsubscribe": f"<{unsub}>"}
            req = urllib.request.Request("https://api.resend.com/emails", data=json.dumps(payload).encode(),
                                         headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json", "User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                r.read()
        return "resend", send_resend
    if os.environ.get("SMTP_URL"):
        u = urllib.parse.urlparse(os.environ["SMTP_URL"])
        user, pw = urllib.parse.unquote(u.username or ""), urllib.parse.unquote(u.password or "")
        frm = frm or user

        def send_smtp(to, subj, html, text, unsub):
            msg = MIMEMultipart("alternative")
            msg["Subject"], msg["From"], msg["To"] = subj, frm, to
            if unsub:
                msg["List-Unsubscribe"] = f"<{unsub}>"
            msg.attach(MIMEText(text, "plain", "utf-8"))
            msg.attach(MIMEText(html, "html", "utf-8"))
            port = u.port or (465 if u.scheme == "smtps" else 587)
            if u.scheme == "smtps":
                s = smtplib.SMTP_SSL(u.hostname, port, timeout=30)
            else:
                s = smtplib.SMTP(u.hostname, port, timeout=30)
                s.starttls()
            with s:
                if user:
                    s.login(user, pw)
                s.sendmail(frm, [to], msg.as_string())
        return "smtp", send_smtp
    return None, None


# ---------------------------------------------------------------- push notifications
def vapid():
    """The push key from VAPID_PRIVATE_KEY (43-character base64url P-256 key), with its public half."""
    priv = os.environ.get("VAPID_PRIVATE_KEY", "").strip()
    if not priv:
        return None
    try:
        import base64
        from cryptography.hazmat.primitives import serialization
        from cryptography.hazmat.primitives.asymmetric import ec
        raw = base64.urlsafe_b64decode(priv + "=" * (-len(priv) % 4))
        if len(raw) != 32:
            raise ValueError("length")
        pk = ec.derive_private_key(int.from_bytes(raw, "big"), ec.SECP256R1())
        pub = pk.public_key().public_bytes(serialization.Encoding.X962, serialization.PublicFormat.UncompressedPoint)
        import pywebpush  # noqa: F401  (checked here so a missing package is reported once)
    except ImportError:
        log("Push: the pywebpush package is missing; sending email only.")
        return None
    except Exception:
        log("Push: VAPID_PRIVATE_KEY isn't a valid key (make one at /push-keys/); sending email only.")
        return None
    return {"priv": priv, "pub": base64.urlsafe_b64encode(pub).rstrip(b"=").decode(), "sub": os.environ.get("VAPID_SUBJECT", "").strip() or "https://" + urllib.parse.urlparse(SITE).netloc}


def push_payload(w, new):
    head, pref = new[0], any(f["pref"] for f in new)
    title = ("★ Preferred site open: " if pref else "Campsite open: ") + head["name"]
    more = len(new) - 1
    body = f'Site {head["site"]}, {fmt_day(head["start"])} for {head["n"]} night{"s" if head["n"] > 1 else ""}' + (f' · {more} more open' if more > 0 else "") + ". Tap to book."
    url = f'https://www.recreation.gov/camping/campsites/{urllib.parse.quote(head["campsite_id"])}' if len(new) == 1 else f"{SITE}#favs"
    return {"title": title[:120], "body": body[:240], "url": url, "tag": "watch-" + str(w["id"])[:40]}


def send_push(v, sub, payload):
    """Returns 'ok', 'gone' (the device unsubscribed: delete it) or 'fail'."""
    from pywebpush import WebPushException, webpush
    try:
        webpush(subscription_info={"endpoint": sub["endpoint"], "keys": {"p256dh": sub["p256dh"], "auth": sub["auth"]}},
                data=json.dumps(payload), vapid_private_key=v["priv"], vapid_claims={"sub": v["sub"]}, ttl=6 * 3600, timeout=20)
        return "ok"
    except WebPushException as e:
        code = getattr(getattr(e, "response", None), "status_code", None)
        return "gone" if code in (404, 410) else "fail"
    except Exception:
        return "fail"


# ---------------------------------------------------------------- Supabase (service role)
class DB:
    def __init__(self, url, key):
        self.url, self.key = url.rstrip("/"), key

    def _req(self, method, path, body=None, prefer=None):
        h = {"apikey": self.key, "Content-Type": "application/json", "User-Agent": DB_UA}
        if not self.key.startswith("sb_secret_"):          # legacy service_role JWT also goes in Authorization
            h["Authorization"] = f"Bearer {self.key}"
        if prefer:
            h["Prefer"] = prefer
        req = urllib.request.Request(self.url + path, method=method, headers=h,
                                     data=json.dumps(body).encode() if body is not None else None)
        with urllib.request.urlopen(req, timeout=30) as r:
            t = r.read().decode()
            return json.loads(t) if t.strip() else None

    def active_watches(self):
        today = dt.date.today().isoformat()
        return self._req("GET", f"/rest/v1/watches?select=*&active=eq.true&to_date=gte.{today}&order=created_at.asc&limit=2000") or []

    def update(self, wid, fields):
        self._req("PATCH", f"/rest/v1/watches?id=eq.{urllib.parse.quote(wid)}", fields, prefer="return=minimal")

    def push_subs(self):
        try:
            return self._req("GET", "/rest/v1/push_subscriptions?select=id,user_id,endpoint,p256dh,auth&limit=5000") or []
        except urllib.error.HTTPError:                          # push.sql not run yet
            return []

    def drop_sub(self, sid):
        self._req("DELETE", f"/rest/v1/push_subscriptions?id=eq.{int(sid)}", prefer="return=minimal")

    def touch_sub(self, sid, when):
        self._req("PATCH", f"/rest/v1/push_subscriptions?id=eq.{int(sid)}", {"last_ok": when}, prefer="return=minimal")

    def set_config(self, key, value):
        self._req("POST", "/rest/v1/app_config?on_conflict=key", {"key": key, "value": value, "updated_at": dt.datetime.now(dt.timezone.utc).isoformat()},
                  prefer="resolution=merge-duplicates,return=minimal")

    def log(self, row):
        try:
            self._req("POST", "/rest/v1/alert_log", row, prefer="return=minimal")
        except Exception as e:                                # alerts.sql not run yet
            log("  (alert_log not written:", type(e).__name__, getattr(e, "code", ""), ")")


def public_url():
    try:
        s = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
        m = re.search(r"LOOPS_SUPABASE\s*=\s*\{\s*url:\s*'(https://[a-z0-9-]+\.supabase\.co)'", s)
        return m.group(1) if m else ""
    except OSError:
        return ""


def make_fetch():
    cache, state = {}, {"n": 0, "last": 0.0}

    def fetch(rec, y, m):
        k = (rec, y, m)
        if k in cache:
            return cache[k]
        if state["n"] >= MAX_FETCH:
            return None
        wait = PACE_S - (time.time() - state["last"])
        if wait > 0:
            time.sleep(wait)
        state["n"] += 1
        state["last"] = time.time()
        url = RG_MONTH.format(id=urllib.parse.quote(str(rec)), y=y, m=m)
        data = None
        for attempt in range(2):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
                with urllib.request.urlopen(req, timeout=30) as r:
                    data = (json.loads(r.read().decode()) or {}).get("campsites") or {}
                break
            except urllib.error.HTTPError as e:
                log(f"  rec.gov {rec} {y}-{m:02d}: HTTP {e.code}")
                if e.code in (429, 503) and attempt == 0:
                    time.sleep(20)
                    continue
                break
            except Exception as e:
                log(f"  rec.gov {rec} {y}-{m:02d}: {type(e).__name__}")
                break
        cache[k] = data
        return data
    fetch.state = state
    return fetch


def main():
    key = os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "").strip()
    url = os.environ.get("SUPABASE_URL", "").strip() or public_url()
    if not key or not url:
        log("Alerts skipped: add the SUPABASE_SERVICE_ROLE_KEY secret (see supabase/ALERTS_SETUP.md).")
        return 0
    dry = os.environ.get("ALERTS_DRY_RUN") == "1"
    via, send = sender()
    log(f"Email: {via or 'none set (logging only)'}{' · dry run' if dry else ''}")
    db = DB(url, key)
    try:
        watches = db.active_watches()
    except urllib.error.HTTPError as e:
        kind = ("secret key (sb_secret_)" if key.startswith("sb_secret_") else
                "PUBLISHABLE key: use the secret key instead" if key.startswith("sb_publishable_") else
                "legacy JWT key" if key.count(".") == 2 else "unrecognized key format")
        try:
            why = re.sub(r"sb_\w+|eyJ[\w.-]+", "[key]", e.read().decode("utf-8", "replace"))[:200]
        except Exception:
            why = ""
        log(f"Could not read watches: HTTP {e.code} with a {kind}, {len(key)} characters. {why}")
        log("Check the SUPABASE_SERVICE_ROLE_KEY secret and that schema.sql ran.")
        return 1
    log(f"{len(watches)} active watch(es)")
    v = vapid()
    subs = {}
    if v:
        if not dry:
            try:
                db.set_config("public:vapid", v["pub"])
            except urllib.error.HTTPError as e:
                log(f"Push: couldn't publish the public key (HTTP {e.code}); run supabase/push.sql.")
        for r in db.push_subs():
            subs.setdefault(r["user_id"], []).append(r)
        log(f"Push: on, {sum(len(x) for x in subs.values())} device(s)")
    fetch = make_fetch()
    now = dt.datetime.now(dt.timezone.utc)
    sent = pushed = 0
    for w in watches:
        wid = w["id"]
        found = evaluate(w, fetch)
        seen = w.get("last_seen") or {}
        before = set(seen.get("keys") or [])
        new = [f for f in found if f["key"] not in before]
        mail_ok = (w.get("spec") or {}).get("notify", True) is not False and bool(w.get("email"))
        devices = subs.get(w.get("user_id"), []) if v else []
        notify = mail_ok or bool(devices)
        last_mail = w.get("notified_at") or w.get("last_notified")
        recent = last_mail and (now - dt.datetime.fromisoformat(last_mail.replace("Z", "+00:00"))) < dt.timedelta(hours=MIN_GAP_H)
        log(f"- watch {wid[:8]}: {len(found)} open, {len(new)} new{' (emailed recently)' if new and recent else ''}")
        summary = (f'{len(found)} open site{"s" if len(found) != 1 else ""}' + (f', e.g. {found[0]["name"]} site {found[0]["site"]} from {fmt_day(found[0]["start"])}' if found else "")) if found else "nothing open yet"
        fields = {"last_checked": now.isoformat()}
        mailed = False
        if new and notify and not recent:
            subj, html, text, unsub = compose(w, new, len(found))
            if devices:
                pay = push_payload(w, new)
                for d in devices:
                    if dry:
                        log(f"  would push: {pay['title']}")
                        continue
                    res = send_push(v, d, pay)
                    if res == "ok":
                        mailed = True
                        pushed += 1
                        try:
                            db.touch_sub(d["id"], now.isoformat())
                        except Exception:
                            pass
                    elif res == "gone":
                        try:
                            db.drop_sub(d["id"])
                        except Exception:
                            pass
                    log(f"  push to device {d['id']}: {res}")
            if mail_ok and (dry or not send):
                log(f"  would email: {subj}")
            elif mail_ok:
                try:
                    send(w["email"], subj, html, text, unsub)
                    mailed = True
                    sent += 1
                    log(f"  emailed: {subj}")
                    db.log({"watch_id": wid, "user_id": w.get("user_id"), "email": w["email"], "subject": subj[:300],
                            "sites": [{k: f[k] for k in ("rec", "site", "start", "n", "pref")} for f in new[:50]], "ok": True})
                except Exception as e:
                    log(f"  email failed: {type(e).__name__}")
                    db.log({"watch_id": wid, "user_id": w.get("user_id"), "email": w["email"], "subject": subj[:300], "ok": False, "error": type(e).__name__})
        if mailed:
            fields.update({"last_notified": now.isoformat(), "notified_at": now.isoformat()})
        # Remember what was open, so the next run only emails sites that newly open. If an email is
        # held back (recent mail, opted out), keep the old list so those sites still count as new later.
        keys = sorted({f["key"] for f in found}) if (mailed or not new or not notify) else sorted({f["key"] for f in found if f["key"] in before})
        fields["last_seen"] = {"keys": keys[:800], "text": (("Alert sent: " if mailed else "") + summary)[:300], "at": now.isoformat()}
        if dry:
            continue
        try:
            db.update(wid, fields)
        except urllib.error.HTTPError as e:
            if e.code == 400:      # alerts.sql not run yet: no last_seen / notified_at columns
                slim = {k: v for k, v in fields.items() if k in ("last_checked", "last_notified")}
                try:
                    db.update(wid, slim)
                except Exception:
                    pass
                log("  note: run supabase/alerts.sql so new-site tracking and unsubscribe links work")
            else:
                log(f"  could not update watch: HTTP {e.code}")
    log(f"Done: {len(watches)} watch(es), {fetch.state['n']} Recreation.gov request(s), {sent} email(s), {pushed} push notification(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
