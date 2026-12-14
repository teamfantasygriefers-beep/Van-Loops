# Daily forum-tips refresh

1. Projects tool: project_read `claude/us-van-travel-knowledge-base.md` (Van Build project). It comes back as a local_file; copy it to /tmp/kb.md.
2. `python3 tools/refresh_forum.py /tmp/kb.md` from the repo root. It may print KB-CHANGED (the nationwide rankings' forum file changed) and then CHANGED or UNCHANGED (the trip tips).
3. If it printed KB-CHANGED, commit data/kb_bullets.json (pushing it re-scores every campground automatically). If it printed CHANGED, also commit index.html, artifact/index.html and forum.json. Push to main. If it printed only UNCHANGED, stop.
4. Only if it printed CHANGED: publish artifact/index.html to the claude.ai artifact 58991905-2110-4ae2-a8e6-e395e5d95541 as `index.html` with publish_files (mode patch, so the photo sprites in ps/ are kept): get_artifact first for base_version; shared_live "public", artifact_title "Road Trip Planner".

Caution: artifact/index.html is the source for the claude.ai page. Any other change to the page must also be copied here, or the next refresh will publish an older page.
