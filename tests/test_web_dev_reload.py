"""`freehand web` dev mode (`FREEHAND_WEB_DEV`): static files read from disk per request, optional auto-reload.

Offline only: the web directory is copied to tmp_path and `server.DEV`/`server.DEV_WEB` are pointed at it, the same
way a developer edits `src/freehand/web/` and refreshes. No real model API is called.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request

import pytest

from freehand import server, session

CSP = ("default-src 'self'; img-src 'self' data: blob: https://www.google.com https://*.gstatic.com; "
       "frame-src 'self' blob: http://localhost:* http://127.0.0.1:*; frame-ancestors 'none'")


def _copy_web(dest):
    dest.mkdir(parents=True, exist_ok=True)
    for p in server.WEB.iterdir():
        if p.is_file() and p.suffix in server.TYPES:
            shutil.copyfile(p, dest / p.name)
    return dest


class _Server:
    def __init__(self, cwd):
        self.httpd, self.hub = server.make_server(cwd)
        self.base = f"http://127.0.0.1:{self.httpd.server_address[1]}"
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()

    def get(self, path, token=True, host=None):
        headers = {}
        if token:
            headers["Authorization"] = f"Bearer {self.hub.token}"
        if host:
            headers["Host"] = host
        req = urllib.request.Request(self.base + path, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                return resp.status, resp.headers, resp.read()
        except urllib.error.HTTPError as exc:
            return exc.code, exc.headers, exc.read()

    def close(self):
        self.httpd.shutdown()
        self.httpd.server_close()


@pytest.fixture()
def dev_web(tmp_path, monkeypatch):
    web = _copy_web(tmp_path / "web")
    monkeypatch.setattr(server, "DEV", True)
    monkeypatch.setattr(server, "DEV_WEB", web)
    return web


@pytest.fixture()
def prod_web(tmp_path, monkeypatch):
    web = _copy_web(tmp_path / "web")
    monkeypatch.setattr(server, "DEV", False)
    monkeypatch.setattr(server, "DEV_WEB", web)
    return web


@pytest.fixture()
def dev_server(tmp_path):
    srv = _Server(tmp_path / "cwd")
    yield srv
    srv.close()


@pytest.fixture()
def prod_server(tmp_path):
    srv = _Server(tmp_path / "cwd")
    yield srv
    srv.close()


def _dev_in_fresh_interpreter(code, env):
    # the package under test is this checkout's src/, whatever interpreter pytest itself happens to run under
    src = str(server.WEB.parent.parent)
    return subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, env=env, timeout=60,
                          cwd=src)


@pytest.mark.parametrize("value,want", [("1", True), ("true", True), ("TRUE", True), (" yes ", True),
                                        ("on", True), ("ON", True), (None, False), ("", False), ("0", False),
                                        ("false", False), ("2", False)])
def test_freehand_web_dev_env_parsing_is_read_once_at_import(value, want):
    env = dict(os.environ)
    env.pop("FREEHAND_WEB_DEV", None)
    env["PYTHONPATH"] = os.pathsep.join([str(server.WEB.parent.parent)] +
                                        ([env["PYTHONPATH"]] if env.get("PYTHONPATH") else []))
    if value is not None:
        env["FREEHAND_WEB_DEV"] = value
    out = _dev_in_fresh_interpreter("from freehand import server; print(server.DEV)", env)
    assert out.returncode == 0, out.stderr
    assert out.stdout.strip() == str(want)
    again = _dev_in_fresh_interpreter("from freehand import server; "
                                      "import os; os.environ['FREEHAND_WEB_DEV'] = '1'; print(server.DEV)",
                                      {k: v for k, v in env.items() if k != "FREEHAND_WEB_DEV"})
    assert again.stdout.strip() == "False"          # changed after import: never flips a running server


def test_dev_mode_serves_edited_file_without_restart(dev_web, dev_server):
    status, headers, _ = dev_server.get("/app.js")
    assert status == 200 and headers["Content-Type"] == "text/javascript; charset=utf-8"
    (dev_web / "app.js").write_text("// dev edit marker\n" + (dev_web / "app.js").read_text())
    status, headers, body = dev_server.get("/app.js")
    assert status == 200 and body.startswith(b"// dev edit marker\n")
    assert headers["Content-Security-Policy"] == CSP


def test_non_dev_mode_still_serves_the_snapshot_exactly(prod_web, prod_server):
    snapshot = server.STATIC["/app.js"][0]
    (prod_web / "app.js").write_bytes(b"// changed on disk\n")
    (prod_web / "brand-new.js").write_text("// added after startup\n")
    status, _, body = prod_server.get("/app.js")
    assert status == 200 and body == snapshot
    assert prod_server.get("/brand-new.js", token=False)[0] == 403
    assert prod_server.get("/brand-new.js")[0] == 404
    assert b"/api/dev/reload.js" not in prod_server.get("/")[2]


def test_dev_mode_serves_a_new_file_and_refuses_unknown_types(dev_web, dev_server):
    (dev_web / "extra.css").write_text("/* new */\n")
    status, headers, body = dev_server.get("/extra.css")
    assert status == 200 and headers["Content-Type"] == "text/css; charset=utf-8" and body == b"/* new */\n"
    (dev_web / "notes.txt").write_text("plain\n")
    assert dev_server.get("/notes.txt")[0] == 404


def test_dev_mode_never_reads_outside_web(dev_web, dev_server, tmp_path):
    secret = "OUTSIDE-SECRET-MARKER"
    (tmp_path / "outside.js").write_text(secret + "\n")            # sibling of the web dir, never inside it
    (dev_web / "link.js").symlink_to(tmp_path / "outside.js")
    for path in ("/../outside.js", "/%2e%2e%2foutside.js", "/..%5coutside.js", "/link.js"):
        status, _, body = dev_server.get(path)
        assert status != 200
        assert secret.encode() not in body


def test_dev_mode_refuses_a_foreign_host_everywhere(dev_web, dev_server):
    assert dev_server.get("/", host="evil.example")[0] == 403
    assert dev_server.get("/app.js", host="evil.example")[0] == 403
    assert dev_server.get("/api/dev/reload", host="evil.example")[0] == 403
    assert dev_server.get("/app.js", token=False, host="evil.example")[0] == 403


def test_dev_static_files_need_no_token_like_production(dev_web, dev_server):
    assert dev_server.get("/app.js", token=False)[0] == 200
    assert dev_server.get("/unknown.js", token=False)[0] == 403     # no pre-auth existence oracle
    assert dev_server.get("/unknown.js")[0] == 404


def test_dev_index_html_is_not_a_route_like_production(dev_web, dev_server):
    index = (dev_web / "index.html").read_bytes()
    for path in ("/index.html", "/%69ndex.html", "/index%2ehtml"):
        status, _, body = dev_server.get(path, token=False)
        assert status == 403 and index[:200] not in body
        status, _, body = dev_server.get(path)
        assert status == 404 and index[:200] not in body


def test_dev_reload_script_loads_without_a_token_but_polling_needs_one(dev_web, dev_server):
    status, headers, body = dev_server.get("/api/dev/reload.js", token=False)
    assert status == 200
    assert headers["Content-Type"].startswith("text/javascript")
    assert headers["Content-Security-Policy"] == "default-src 'none'"
    assert b"/api/dev/reload" in body and b"freehandAuthHeaders" in body and b"location.reload" in body
    assert dev_server.get("/api/dev/reload", token=False)[0] == 403


def test_dev_reload_version_is_stable_then_flips_on_edit_add_and_delete(dev_web, dev_server):
    status, _, body = dev_server.get("/api/dev/reload")
    assert status == 200
    payload = json.loads(body)
    assert payload["dev"] is True and payload["version"]
    first = payload["version"]
    status, _, body = dev_server.get("/api/dev/reload")
    assert json.loads(body)["version"] == first                    # no change, no flip
    target = dev_web / "app.js"
    original = target.read_text()
    same_size = original[:10] + ("X" if original[10] != "X" else "Y") + original[11:]
    assert len(same_size) == len(original)
    target.write_text(same_size)
    os.utime(target, ns=(time.time_ns(), time.time_ns() + 1_000_000_000))   # same size, newer mtime_ns
    status, _, body = dev_server.get("/api/dev/reload")
    edited = json.loads(body)["version"]
    assert edited != first
    (dev_web / "extra.css").write_text("/* appeared */\n")
    status, _, body = dev_server.get("/api/dev/reload")
    added = json.loads(body)["version"]
    assert added != edited
    (dev_web / "extra.css").unlink()
    status, _, body = dev_server.get("/api/dev/reload")
    assert json.loads(body)["version"] != added


def test_dev_reload_endpoints_do_not_exist_without_dev_mode(prod_web, prod_server):
    assert prod_server.get("/api/dev/reload")[0] == 404
    assert prod_server.get("/api/dev/reload", token=False)[0] == 403
    assert prod_server.get("/api/dev/reload.js")[0] == 404
    assert prod_server.get("/api/dev/reload.js", token=False)[0] == 403


def test_dev_root_is_themed_and_carries_the_reload_poller(dev_web, dev_server):
    session.save_setting("web_theme", "light")
    status, headers, body = dev_server.get("/")
    assert status == 200
    assert headers["Content-Security-Policy"] == CSP
    assert b'<html lang="en" data-theme="light">' in body
    assert b'<script src="/api/dev/reload.js"></script>' in body
    (dev_web / "index.html").write_bytes((dev_web / "index.html").read_bytes().replace(b"<title>Freehand</title>",
                                                                                        b"<title>Freehand dev</title>"))
    status, _, body = dev_server.get("/")
    assert b"<title>Freehand dev</title>" in body and b'data-theme="light"' in body
    assert dev_server.get("/?token=wrong")[0] == 403
    assert dev_server.get(f"/?token={dev_server.hub.token}")[0] == 200


def test_dev_deleted_file_is_a_404_and_the_server_lives_on(dev_web, dev_server):
    (dev_web / "timeline.js").unlink()
    assert dev_server.get("/timeline.js")[0] == 404
    (dev_web / "index.html").unlink()
    assert dev_server.get("/")[0] == 404
    assert dev_server.get("/app.js")[0] == 200


def test_dev_directory_named_like_a_page_file_is_a_plain_404(dev_web, dev_server):
    (dev_web / "folder.js").mkdir()
    status, _, body = dev_server.get("/folder.js")
    assert status == 404
    assert b"Traceback" not in body
    assert dev_server.get("/")[0] == 200


def test_dev_edits_do_not_change_the_running_servers_reported_build(dev_web, dev_server):
    dev_server.hub.build = "sentinel-build-before-edits"
    status, _, body = dev_server.get("/api/ping")
    assert status == 200 and json.loads(body)["build"] == "sentinel-build-before-edits"
    (dev_web / "app.js").write_text((dev_web / "app.js").read_text() + "\n// edit\n")
    status, _, body = dev_server.get("/api/ping")
    assert status == 200 and json.loads(body)["build"] == "sentinel-build-before-edits"
