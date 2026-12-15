# Tasks

## 1. Dev-mode static serving

- [x] 1.1 Add `FREEHAND_WEB_DEV` parsing (truthy: 1/true/yes/on, case-insensitive; else off) read once at import in `src/freehand/server.py`. Verify: `server.DEV` reflects a fresh interpreter started with/without the variable.
- [x] 1.2 In dev mode, serve static files by reading from WEB per request (single-segment names only, suffix in TYPES, resolve-and-contain check; `/` → `index.html` through `themed()`). Verify: edited/new files appear without restart (tests 3.x).

## 2. Auto-refresh (dev only)

- [x] 2.1 Add `GET /api/dev/reload` inside the authenticated `get()` routing returning a version stamp derived from WEB files; 404 when dev is off. Verify: test 3.5.
- [x] 2.2 Serve the poller as `GET /api/dev/reload.js` (authenticated) and inject `<script src="/api/dev/reload.js"></script>` into dev-mode `/` only. Verify: test 3.6 shows the script tag in dev and its absence otherwise; CSP unchanged.

## 3. Tests (`tests/test_web_dev_reload.py`, offline, tmp WEB copy)

- [x] 3.1 (a) dev mode: edited file returns new content.
- [x] 3.2 (b) non-dev mode: edited file still returns snapshot content; new file 404.
- [x] 3.3 (c) dev mode: new file with allowed suffix served with correct Content-Type; unknown suffix not served.
- [x] 3.4 (d) dev mode: path traversal (`/../`, encoded) refused; foreign Host 403.
- [x] 3.5 (e) `/api/dev/reload` requires token in dev mode (403 without), returns changing stamp after edit; 404 when dev off.
- [x] 3.6 (f) `/` themed in dev mode (data-theme from settings); no poller script injected when dev off; `/api/ping` build unchanged by edits.
- [x] 3.7 Deleted web file in dev mode → 404 and server still serves `/` afterwards.

## 4. Docs and verification

- [x] 4.1 Add `FREEHAND_WEB_DEV` section to `docs/web-ui.md` (enable, scope: static frontend only, Python still needs restart, relation to `desktop/development.js`, no CLI text change). Verify: section present, `git diff` shows no unrelated text changes.
- [x] 4.2 Run `uv run pyflakes src tests` (no output), affected tests, and `openspec validate --change web-dev-reload`; record outputs for the PR.

## Workflow follow-up

- Archive this change after merge (coordinator), then sync specs if desired.
