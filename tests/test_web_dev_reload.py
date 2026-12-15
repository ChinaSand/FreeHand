"""`freehand web` dev mode (`FREEHAND_WEB_DEV`): static files read from disk per request, optional auto-reload.

Offline only: the web directory is copied to tmp_path and `server.DEV`/`server.DEV_WEB` are pointed at it, the same
way a developer edits `src/freehand/web/` and refreshes. No real model API is called.
"""
from __future__ import annotations

import json
import shutil
import threading
import urllib.error
import urllib.request

import pytest

from freehand import server, session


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


def test_dev_mode_serves_edited_file_without_restart(dev_web, dev_server):
    status, headers, _ = dev_server.get("/app.js")
    assert status == 200 and headers["Content-Type"] == "text/javascript; charset=utf-8"
    (dev_web / "app.js").write_text("// dev edit marker\n" + (dev_web / "app.js").read_text())
    status, _, body = dev_server.get("/app.js")
    assert status == 200 and body.startswith(b"// dev edit marker\n")


def test_non_dev_mode_still_serves_the_snapshot(prod_web, prod_server):
    original = (prod_web / "app.js").read_bytes()
    (prod_web / "app.js").write_bytes(b"// changed on disk\n")
    (prod_web / "brand-new.js").write_text("// added after startup\n")
    status, _, body = prod_server.get("/app.js")
    assert status == 200 and body[: len(original)] == original[: len(body)] and body != b"// changed on disk\n"
    assert prod_server.get("/brand-new.js")[0] == 404
    assert b"/api/dev/reload.js" not in prod_server.get("/")[2]


def test_dev_mode_serves_a_new_file_and_refuses_unknown_types(dev_web, dev_server):
    (dev_web / "extra.css").write_text("/* new */\n")
    status, headers, body = dev_server.get("/extra.css")
    assert status == 200 and headers["Content-Type"] == "text/css; charset=utf-8" and body == b"/* new */\n"
    (dev_web / "notes.txt").write_text("plain\n")
    assert dev_server.get("/notes.txt")[0] == 404


def test_dev_mode_refuses_traversal_and_a_foreign_host(dev_web, dev_server):
    for path in ("/../server.py", "/%2e%2e%2fserver.py", "/..%2fserver.py", "/sub/../../server.py"):
        status, _, body = dev_server.get(path)
        assert status in (403, 404) and b"freehand web" not in body[:2000] or status != 200
        assert status != 200
    status, _, _ = dev_server.get("/", host="evil.example")
    assert status == 403


def test_dev_reload_endpoint_needs_the_token_and_tracks_changes(dev_web, dev_server):
    assert dev_server.get("/api/dev/reload", token=False)[0] == 403
    status, _, body = dev_server.get("/api/dev/reload")
    assert status == 200
    first = json.loads(body)["version"]
    (dev_web / "extra.css").write_text("/* appeared */\n")
    status, _, body = dev_server.get("/api/dev/reload")
    assert status == 200 and json.loads(body)["version"] != first
    status, headers, body = dev_server.get("/api/dev/reload.js")
    assert status == 200 and headers["Content-Type"].startswith("text/javascript") and b"location.reload" in body
    assert dev_server.get("/api/dev/reload.js", token=False)[0] == 403


def test_dev_reload_endpoints_do_not_exist_without_dev_mode(prod_web, prod_server):
    assert prod_server.get("/api/dev/reload")[0] == 404
    assert prod_server.get("/api/dev/reload.js")[0] == 404


def test_dev_root_is_themed_and_carries_the_reload_poller(dev_web, dev_server):
    session.save_setting("web_theme", "light")
    status, _, body = dev_server.get("/")
    assert status == 200
    assert b'<html lang="en" data-theme="light">' in body
    assert b'<script src="/api/dev/reload.js"></script>' in body
    (dev_web / "index.html").write_bytes((dev_web / "index.html").read_bytes().replace(b"<title>Freehand</title>",
                                                                                        b"<title>Freehand dev</title>"))
    status, _, body = dev_server.get("/")
    assert b"<title>Freehand dev</title>" in body and b'data-theme="light"' in body


def test_dev_deleted_file_is_a_404_and_the_server_lives_on(dev_web, dev_server):
    (dev_web / "timeline.js").unlink()
    assert dev_server.get("/timeline.js")[0] == 404
    assert dev_server.get("/")[0] == 200
    assert dev_server.get("/app.js")[0] == 200


def test_dev_edits_do_not_change_the_reported_build(dev_web, dev_server):
    status, _, body = dev_server.get("/api/ping")
    assert status == 200
    build = json.loads(body)["build"]
    (dev_web / "app.js").write_text((dev_web / "app.js").read_text() + "\n// edit\n")
    status, _, body = dev_server.get("/api/ping")
    assert status == 200 and json.loads(body)["build"] == build
