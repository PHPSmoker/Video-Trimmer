from __future__ import annotations

import ctypes
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

DIALOG_TEXTS = {
    "pl": {
        "files_title": "Wybierz filmy do skrócenia (możesz zaznaczyć wiele)",
        "video_files": "Pliki wideo",
        "audio_title": "Wybierz podkład muzyczny",
        "audio_files": "Pliki audio",
        "all_files": "Wszystkie pliki",
        "folder_title": "Wybierz folder z filmami",
        "output_title": "Wybierz folder docelowy dla przyciętych filmów",
    },
    "en": {
        "files_title": "Select videos to trim (multiple selection supported)",
        "video_files": "Video files",
        "audio_title": "Select background music",
        "audio_files": "Audio files",
        "all_files": "All files",
        "folder_title": "Select folder with videos",
        "output_title": "Select output folder for trimmed videos",
    },
}

VIDEO_PATTERNS_TK = "*.mp4 *.mkv *.mov *.webm *.avi *.m4v *.ts *.mts *.m2ts *.flv *.wmv"
VIDEO_PATTERNS_PS = "*.mp4;*.mkv;*.mov;*.webm;*.avi;*.m4v;*.ts;*.mts;*.m2ts;*.flv;*.wmv"
AUDIO_PATTERNS_TK = "*.mp3 *.wav *.m4a *.aac *.flac *.ogg *.opus *.wma"
AUDIO_PATTERNS_PS = "*.mp3;*.wav;*.m4a;*.aac;*.flac;*.ogg;*.opus;*.wma"

SUBPROCESS_FLAGS = getattr(subprocess, "CREATE_NO_WINDOW", 0) if os.name == "nt" else 0


def _enable_dpi_awareness() -> None:
    if os.name != "nt":
        return
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass


def _normalize_mode(mode: str) -> str:
    if mode == "video_files":
        return "files"
    if mode in ("files", "folder", "output", "audio_file"):
        return mode
    return "files"


def _pick_via_tkinter(
    mode: str,
    txt: dict[str, str],
    initial_dir: str | None,
    custom_title: str | None = None,
) -> Any:
    import tkinter as tk
    from tkinter import filedialog

    _enable_dpi_awareness()
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    root.update()
    try:
        if mode == "files":
            paths = filedialog.askopenfilenames(
                parent=root,
                title=custom_title or txt["files_title"],
                initialdir=initial_dir,
                filetypes=[
                    (txt["video_files"], VIDEO_PATTERNS_TK),
                    (txt["all_files"], "*.*"),
                ],
            )
            return list(paths) if paths else []
        if mode == "audio_file":
            path = filedialog.askopenfilename(
                parent=root,
                title=custom_title or txt["audio_title"],
                initialdir=initial_dir,
                filetypes=[
                    (txt["audio_files"], AUDIO_PATTERNS_TK),
                    (txt["all_files"], "*.*"),
                ],
            )
            return path or ""
        if mode == "folder":
            folder = filedialog.askdirectory(
                parent=root,
                title=custom_title or txt["folder_title"],
                initialdir=initial_dir,
                mustexist=True,
            )
            return folder or ""
        if mode == "output":
            folder = filedialog.askdirectory(
                parent=root,
                title=custom_title or txt["output_title"],
                initialdir=initial_dir,
            )
            return folder or ""
        return None
    finally:
        root.destroy()


def _pick_via_powershell(
    mode: str,
    txt: dict[str, str],
    initial_dir: str | None,
    custom_title: str | None = None,
) -> Any:
    """Fallback native Windows picker using .NET System.Windows.Forms if tkinter is unavailable."""
    env = os.environ.copy()
    env["EC_INIT_DIR"] = initial_dir or ""

    utf8_prefix = (
        "[Console]::OutputEncoding = [System.Text.Encoding]::UTF8; "
        "Add-Type -AssemblyName System.Windows.Forms; "
        "$owner = New-Object System.Windows.Forms.Form; "
        "$owner.TopMost = $true; $owner.StartPosition = 'CenterScreen'; "
    )

    if mode == "files":
        env["EC_TITLE"] = custom_title or txt["files_title"]
        env["EC_FILTER"] = f"{txt['video_files']}|{VIDEO_PATTERNS_PS}|{txt['all_files']}|*.*"
        ps = (
            utf8_prefix
            + "$d = New-Object System.Windows.Forms.OpenFileDialog; "
            + "$d.Title = $env:EC_TITLE; $d.Filter = $env:EC_FILTER; $d.Multiselect = $true; "
            + "if ($env:EC_INIT_DIR -and (Test-Path $env:EC_INIT_DIR)) { $d.InitialDirectory = $env:EC_INIT_DIR }; "
            + "$r = $d.ShowDialog($owner); $owner.Dispose(); "
            + "if ($r -eq [System.Windows.Forms.DialogResult]::OK) { ConvertTo-Json -InputObject @($d.FileNames) -Compress } else { '[]' }"
        )
    elif mode == "audio_file":
        env["EC_TITLE"] = custom_title or txt["audio_title"]
        env["EC_FILTER"] = f"{txt['audio_files']}|{AUDIO_PATTERNS_PS}|{txt['all_files']}|*.*"
        ps = (
            utf8_prefix
            + "$d = New-Object System.Windows.Forms.OpenFileDialog; "
            + "$d.Title = $env:EC_TITLE; $d.Filter = $env:EC_FILTER; $d.Multiselect = $false; "
            + "if ($env:EC_INIT_DIR -and (Test-Path $env:EC_INIT_DIR)) { $d.InitialDirectory = $env:EC_INIT_DIR }; "
            + "$r = $d.ShowDialog($owner); $owner.Dispose(); "
            + "if ($r -eq [System.Windows.Forms.DialogResult]::OK) { ConvertTo-Json -InputObject $d.FileName -Compress } else { '\"\"' }"
        )
    else:
        default_title = txt["folder_title"] if mode == "folder" else txt["output_title"]
        env["EC_TITLE"] = custom_title or default_title
        ps = (
            utf8_prefix
            + "$d = New-Object System.Windows.Forms.FolderBrowserDialog; "
            + "$d.Description = $env:EC_TITLE; $d.ShowNewFolderButton = $true; "
            + "if ($env:EC_INIT_DIR -and (Test-Path $env:EC_INIT_DIR)) { $d.SelectedPath = $env:EC_INIT_DIR }; "
            + "$r = $d.ShowDialog($owner); $owner.Dispose(); "
            + "if ($r -eq [System.Windows.Forms.DialogResult]::OK) { ConvertTo-Json -InputObject $d.SelectedPath -Compress } else { '\"\"' }"
        )

    res = subprocess.run(
        ["powershell", "-NoProfile", "-STA", "-Command", ps],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
        creationflags=SUBPROCESS_FLAGS,
        timeout=300,
    )
    out = res.stdout.strip()
    return json.loads(out) if out else ([] if mode == "files" else "")


def run_dialog_subprocess(
    mode: str,
    title: str | None = None,
    initial_dir: str | None = None,
    lang: str = "pl",
    timeout: int = 300,
) -> Any:
    """Runs the native picker in an isolated child process (safe to call from FastAPI threads)."""
    safe_mode = _normalize_mode(mode)
    safe_lang = "en" if lang == "en" else "pl"
    cmd = [sys.executable, str(Path(__file__).resolve()), safe_mode, safe_lang]
    init_arg = initial_dir if (initial_dir and Path(initial_dir).exists()) else ""
    if init_arg or title:
        cmd.append(init_arg)
    if title:
        cmd.append(title)

    env = os.environ.copy()
    env["PYTHONUTF8"] = "1"

    res = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
        creationflags=SUBPROCESS_FLAGS,
        timeout=timeout,
    )
    if res.returncode != 0:
        raise RuntimeError(res.stderr.strip() or "Failed to open native Windows dialog.")
    out = res.stdout.strip()
    return json.loads(out) if out else ([] if safe_mode == "files" else "")


def pick_folder(
    title: str | None = None,
    initial_dir: str | None = None,
    lang: str = "pl",
) -> str:
    res = run_dialog_subprocess("folder", title=title, initial_dir=initial_dir, lang=lang)
    return str(res) if res else ""


def pick_output_dir(
    title: str | None = None,
    initial_dir: str | None = None,
    lang: str = "pl",
) -> str:
    res = run_dialog_subprocess("output", title=title, initial_dir=initial_dir, lang=lang)
    return str(res) if res else ""


def pick_video_files(
    title: str | None = None,
    initial_dir: str | None = None,
    lang: str = "pl",
) -> list[str]:
    res = run_dialog_subprocess("files", title=title, initial_dir=initial_dir, lang=lang)
    return [str(p) for p in res] if isinstance(res, list) else []


def pick_audio_file(
    title: str | None = None,
    initial_dir: str | None = None,
    lang: str = "pl",
) -> str:
    res = run_dialog_subprocess("audio_file", title=title, initial_dir=initial_dir, lang=lang)
    return str(res) if res else ""


def main() -> None:
    mode = _normalize_mode(sys.argv[1] if len(sys.argv) > 1 else "files")
    lang = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] in DIALOG_TEXTS else "pl"
    initial_dir = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] else None
    custom_title = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] else None
    txt = DIALOG_TEXTS[lang]

    try:
        result = _pick_via_tkinter(mode, txt, initial_dir, custom_title)
    except Exception:
        result = _pick_via_powershell(mode, txt, initial_dir, custom_title)

    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
