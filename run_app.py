from __future__ import annotations

import argparse
import atexit
import json
import os
import shutil
import socket
import subprocess
import threading
import time
import urllib.request
import webbrowser
from pathlib import Path

import uvicorn

import version as app_meta
from app.server import app

ROOT_DIR = Path(__file__).resolve().parent
PORT_FILE = ROOT_DIR / ".studio_port.json"
DEFAULT_PORT = 8765


def find_free_port(preferred: int = DEFAULT_PORT, span: int = 10) -> int:
    for port in range(preferred, preferred + span):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


def find_app_browser() -> str | None:
    candidates = [
        Path(os.environ.get("PROGRAMFILES(X86)", "")) / "Microsoft/Edge/Application/msedge.exe",
        Path(os.environ.get("PROGRAMFILES", "")) / "Microsoft/Edge/Application/msedge.exe",
        Path(os.environ.get("PROGRAMFILES", "")) / "Google/Chrome/Application/chrome.exe",
        Path(os.environ.get("PROGRAMFILES(X86)", "")) / "Google/Chrome/Application/chrome.exe",
        Path(os.environ.get("LOCALAPPDATA", "")) / "Google/Chrome/Application/chrome.exe",
    ]
    for p in candidates:
        if p.exists():
            return str(p)
    return shutil.which("msedge") or shutil.which("chrome")


def open_when_ready(url: str) -> None:
    health_url = f"{url}/api/health"
    for _ in range(50):
        try:
            with urllib.request.urlopen(health_url, timeout=0.5) as resp:
                if resp.status == 200:
                    break
        except Exception:
            time.sleep(0.15)

    browser = find_app_browser()
    if browser:
        try:
            subprocess.Popen(
                [browser, f"--app={url}", "--window-size=1420,880"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return
        except Exception:
            pass
    webbrowser.open(url)


def _write_port_file(port: int, url: str) -> None:
    payload = {
        "app": "eventcut-studio",
        "port": port,
        "pid": os.getpid(),
        "url": url,
        "started_at": round(time.time(), 3),
    }
    try:
        tmp = PORT_FILE.with_suffix(".tmp")
        tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(PORT_FILE)
    except OSError:
        pass


def _cleanup_port_file() -> None:
    try:
        if not PORT_FILE.exists():
            return
        data = json.loads(PORT_FILE.read_text(encoding="utf-8"))
        if data.get("pid") == os.getpid():
            PORT_FILE.unlink(missing_ok=True)
    except Exception:
        pass


def main() -> None:
    parser = argparse.ArgumentParser(description="EventCut Studio — local server launcher")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=0)
    parser.add_argument("--no-browser", action="store_true")
    args, _ = parser.parse_known_args()

    env_port = int(os.environ.get("EVENTCUT_PORT", "0") or "0")
    requested_port = args.port or env_port
    if requested_port > 0:
        port = 0
        for _ in range(10):
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                try:
                    s.bind((args.host, requested_port))
                    port = requested_port
                    break
                except OSError:
                    time.sleep(0.2)
        if port == 0:
            port = find_free_port(requested_port)
    else:
        port = find_free_port(DEFAULT_PORT)
    url = f"http://{args.host}:{port}"

    _write_port_file(port, url)
    atexit.register(_cleanup_port_file)

    print("=" * 56)
    print(f"  {app_meta.APP_NAME} v{app_meta.APP_VERSION} — Bezstratne przycinanie filmow")
    print(f"  Adres lokalny / Local URL: {url}")
    print("  Zamknij to okno, aby wylaczyc serwer aplikacji.")
    print("=" * 56)

    no_browser = args.no_browser or os.environ.get("EVENTCUT_NO_BROWSER") == "1"
    if not no_browser:
        threading.Thread(target=open_when_ready, args=(url,), daemon=True).start()

    config = uvicorn.Config(app, host=args.host, port=port, log_level="warning")
    server = uvicorn.Server(config)
    app.state.server_port = port
    app.state.request_shutdown = lambda: setattr(server, "should_exit", True)

    try:
        server.run()
    finally:
        _cleanup_port_file()


if __name__ == "__main__":
    main()
