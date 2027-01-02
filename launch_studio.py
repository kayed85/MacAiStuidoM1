#!/usr/bin/env python3
"""Native macOS launcher for Phosphene Studio (auto-updates from kayed85/MacAiStuidoM1)."""
from __future__ import annotations

import os
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PYTHON = ROOT / ".venv" / "bin" / "python"


def sync_from_repo() -> None:
    """Pull latest updates from origin/main (kayed85/MacAiStuidoM1) if online."""
    try:
        subprocess.run(
            ["git", "fetch", "origin", "main", "--quiet"],
            cwd=str(ROOT),
            timeout=6,
            check=False,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        behind = subprocess.check_output(
            ["git", "rev-list", "--count", "HEAD..origin/main"],
            cwd=str(ROOT),
            text=True,
            timeout=4,
        ).strip()
        if behind.isdigit() and int(behind) > 0:
            print(f"[update] Pulling {behind} new commit(s) from origin/main...")
            res = subprocess.run(
                ["git", "pull", "--ff-only", "origin", "main"],
                cwd=str(ROOT),
                timeout=30,
                check=False,
            )
            if res.returncode == 0 and (ROOT / "apply_patches.py").is_file():
                subprocess.run(
                    [str(PYTHON), str(ROOT / "apply_patches.py"), str(ROOT)],
                    cwd=str(ROOT),
                    check=False,
                )
    except Exception as exc:
        print(f"[update] Skipped auto-update check: {exc}")


def pick_port(start: int = 8198) -> int:
    for p in range(start, start + 50):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(("127.0.0.1", p)) != 0:
                return p
    return start


def wait_ready(port: int, proc: subprocess.Popen, timeout: float = 30.0) -> bool:
    url = f"http://127.0.0.1:{port}/version"
    t0 = time.monotonic()
    while time.monotonic() - t0 < timeout:
        if proc.poll() is not None:
            return False
        try:
            with urllib.request.urlopen(url, timeout=1.0) as r:
                if r.status == 200:
                    return True
        except Exception:
            time.sleep(0.25)
    return False


def main() -> None:
    sync_from_repo()
    port = pick_port(8198)
    env = os.environ.copy()
    env["LTX_PORT"] = str(port)
    env["PHOSPHENE_NO_BROWSER"] = "1"
    env["PYTHONUNBUFFERED"] = "1"

    env_py = ROOT / "ltx-2-mlx" / "env" / "bin" / "python"
    panel_py = env_py if env_py.is_file() else PYTHON
    panel_proc = subprocess.Popen(
        [str(panel_py), str(ROOT / "mlx_ltx_panel.py")],
        cwd=str(ROOT),
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        if not wait_ready(port, panel_proc, timeout=30.0):
            print("[error] Phosphene backend failed to start.")
            return
        import webview

        try:
            from AppKit import NSApplication, NSImage
            from Foundation import NSProcessInfo
            NSProcessInfo.processInfo().setProcessName_("MacAiStuidoM1")
            app = NSApplication.sharedApplication()
            icon_path = ROOT / "assets" / "macai_studio_m1_icon.png"
            if icon_path.is_file():
                img = NSImage.alloc().initWithContentsOfFile_(str(icon_path))
                if img:
                    app.setApplicationIconImage_(img)
        except Exception:
            pass

        webview.create_window(
            "MacAiStuidoM1",
            f"http://127.0.0.1:{port}/",
            width=1440,
            height=920,
            min_size=(1024, 680),
            background_color="#0e0f14",
        )
        webview.start()
    finally:
        if panel_proc.poll() is None:
            panel_proc.terminate()
            try:
                panel_proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                panel_proc.kill()


if __name__ == "__main__":
    main()
