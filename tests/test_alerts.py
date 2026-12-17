"""Offline tests for tools/alerts_check.py (no network): python3 tests/test_alerts.py"""
import datetime as dt, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
import alerts_check as A

FIX = json.load(open(os.path.join(os.path.dirname(__file__), "fixtures", "recgov_month.json")))
def fetch(rec, y, m):
    return FIX["campsites"] if (y, m) == (2027, 7) else {}

# site-number parsing
assert A.parse_best(["9, 11, 20-23", "A27 and A038"]) == {"9", "11", "20", "21", "22", "23", "20-23", "A27", "A38"}, A.parse_best(["9, 11, 20-23", "A27 and A038"])
assert A.norm_site("009") == "9" and A.norm_site("A027") == "A27"
assert A.norm_site("SITE:010") == "10" and A.norm_site("Site 64") == "64" and A.norm_site("038-039") == "38-39" and A.norm_site("WINTERSCANANDPAY") == "WINTERSCANANDPAY"
assert "15-16" in A.parse_best(["15-16"]) and {"15", "16"} <= A.parse_best(["15-16"])

orig_today = A.dt.date
class FakeDate(dt.date):
    @classmethod
    def today(cls): return cls(2027, 6, 1)
A.dt.date = FakeDate

w = {"id": "w1", "from_date": "2027-07-01", "to_date": "2027-07-10", "nights": 2, "pref_only": False, "email": "x@example.com",
     "spec": {"checks": [{"rec": "232447", "name": "Upper Pines", "first": "2027-07-01", "last": "2027-07-08", "n": 2, "best": ["12, 14"]}]}}
f = A.evaluate(w, fetch)
keys = [(x["site"], x["start"], x["pref"]) for x in f]
# 012: open Jul 3-4 (2 nights) -> preferred, first; 044: open Jul 5-7; 101: only 1 night open -> excluded; 007: reserved
assert keys == [("012", "2027-07-03", True), ("044", "2027-07-05", False)], keys
# 3 nights: only 044 qualifies
w3 = json.loads(json.dumps(w)); w3["spec"]["checks"][0]["n"] = 3
assert [x["site"] for x in A.evaluate(w3, fetch)] == ["044"]
# preferred-only drops 044
wp = dict(w, pref_only=True)
assert [x["site"] for x in A.evaluate(wp, fetch)] == ["012"]
# old-style camp watch without spec.checks (recgov_id + nights)
wc = {"id": "w2", "from_date": "2027-07-01", "to_date": "2027-07-10", "nights": 2, "recgov_id": "232447", "name": "Upper Pines", "preferred_sites": ["12"], "spec": {}}
assert [x["site"] for x in A.evaluate(wc, fetch)] == ["012", "044"]
# months spanned
assert A.months_for("2027-06-29", "2027-06-30", 3) == [(2027, 6), (2027, 7)]
# email text
subj, html, text, unsub = A.compose(dict(w, name="Upper Pines", unsub_token="00000000-0000-0000-0000-000000000000"), f, len(f))
assert subj.startswith("★ Preferred site open: Upper Pines site 012"), subj
assert "unsubscribe/?t=00000000" in html and "recreation.gov/camping/campsites/" in html and "Book this site" in html
print("alerts tests: all passed")
print("subject:", subj)
A.dt.date = orig_today

# ---- main loop against a fake Supabase and a fake mailer: one email for new sites, none on the next run
A.dt.date = FakeDate
store = {"w1": dict(w, unsub_token="tok-1", user_id="u1", name="Upper Pines", last_seen={}, notified_at=None)}
sent, logs = [], []
class FakeDB:
    def __init__(self, *a): pass
    def active_watches(self): return [json.loads(json.dumps(v)) for v in store.values()]
    def update(self, wid, fields): store[wid].update(json.loads(json.dumps(fields)))
    def log(self, row): logs.append(row)
A.DB = FakeDB
A.make_fetch = lambda: (lambda rec, y, m: fetch(rec, y, m))
A.make_fetch().__dict__  # noqa
def mk():
    f = lambda rec, y, m: fetch(rec, y, m); f.state = {"n": 0}; return f
A.make_fetch = mk
A.sender = lambda: ("fake", lambda to, s, h, t, u: sent.append((to, s, u)))
os.environ["SUPABASE_SERVICE_ROLE_KEY"] = "test"; os.environ["SUPABASE_URL"] = "https://example.supabase.co"
assert A.main() == 0 and len(sent) == 1 and sent[0][2].endswith("t=tok-1"), sent
assert store["w1"]["notified_at"] and len(store["w1"]["last_seen"]["keys"]) == 2 and len(logs) == 1
assert A.main() == 0 and len(sent) == 1, "no repeat email for the same open sites"
# a newly opened site inside 6 hours is held back, and still counts as new later
FIX["campsites"]["1004"]["availabilities"]["2027-07-08T00:00:00Z"] = "Available"
FIX["campsites"]["1004"]["availabilities"]["2027-07-09T00:00:00Z"] = "Available"
assert A.main() == 0 and len(sent) == 1, "rate limit holds the second email"
assert not any(k.split("|")[1] == "1004" for k in store["w1"]["last_seen"]["keys"])
store["w1"]["notified_at"] = "2020-01-01T00:00:00+00:00"
assert A.main() == 0 and len(sent) == 2 and "007" in sent[1][1], sent
print("main loop: one email per new opening, 6-hour limit held:", [s[1] for s in sent])
