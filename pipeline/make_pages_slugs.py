import json, re, unicodedata
h = open("site_index.html").read()
a = h.index('<script id="data" type="application/json">') + 42
D = json.loads(h[a:h.index("</script>", a)].replace("<\\/", "</"))
def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:70]

used = set()
def camp_slug(c):
    s = slug(c["name"]); s = s if s not in used else slug(c["name"] + " " + c["area"]); used.add(s); return s
camps = sorted(D["camps"], key=lambda c: (c["area"], c["name"]))
CS = {c["id"]: camp_slug(c) for c in camps}
