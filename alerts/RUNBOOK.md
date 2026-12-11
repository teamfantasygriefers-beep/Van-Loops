# Hourly campsite check

Used by the "Campsite availability alerts" scheduled task. Artifact slug: `58991905-2110-4ae2-a8e6-e395e5d95541` (public: every db_write needs `shared_live: "public"`).
Preferred ("best") sites per campground live in watch.json under "prefs" (built from mapwork/prefs.py); openings at those sites are headlined in the email ("★ Preferred site open: …"). A watch with "prefOnly": true only emails for preferred sites.

1. `db_query` collection `favorites`, then `alerts`. Save each as a JSON list of `{"id","version","data"}` to `/tmp/vl/fav.json` and `/tmp/vl/alerts.json`. If `favorites` is empty, stop.
2. `git clone --depth 1 https://github.com/teamfantasygriefers-beep/van-loops /tmp/repo` (or `git -C /tmp/repo pull`).
3. `python3 /tmp/repo/alerts/check.py prepare /tmp/vl/fav.json /tmp/vl/alerts.json /tmp/vl`
4. For each of `rg.js` (Recreation.gov) and `rc.js` (ReserveCalifornia) that has checks: in Claude in Chrome, open a new tab at `https://www.recreation.gov/` or `https://www.reservecalifornia.com/`, Read the .js file, run its full text with `javascript_tool`, then call `get_page_text` every ~15 s until the text ends with `END` (give up after 5 min). Save the page text to `/tmp/vl/rg.txt` / `/tmp/vl/rc.txt`.
5. `python3 /tmp/repo/alerts/check.py report /tmp/vl /tmp/vl/rg.txt /tmp/vl/rc.txt /tmp/vl/fav.json /tmp/vl/alerts.json`
6. For each entry in `/tmp/vl/out.json` `emails`: Gmail `send_message` with `to`, `subject`, `htmlBody`, `body`.
7. For each entry in `writes`: `db_write` op `set` at `path` with `data` (add `ifVersion` = `version` when it is not null).
8. Close the tabs you opened.

Watch items with kind "route" come from the Build a route tab. They carry their own stops in `legs` ([{to, off, n, camps}]) instead of a plan key; check.py treats them like trips.
