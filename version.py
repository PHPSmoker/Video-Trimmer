"""Single source of truth for EventCut Studio version and release metadata.

Shared across the web backend, UI, launcher, and self-updater.
"""

from __future__ import annotations

APP_NAME = "EventCut Studio"
APP_SLUG = "eventcut-studio"
APP_VERSION = "1.2.2"

GITHUB_REPO = "PHPSmoker/Video-Trimmer"
RELEASE_ASSET_PREFIX = "EventCut-Studio-"
RELEASE_ASSET_SUFFIX = "-Windows.zip"

LAUNCHER_SCRIPT_WIN = "START.bat"
LAUNCHER_SCRIPT_UNIX = "start.sh"
ENTRY_REQUIRED_FILES = ("run_app.py", "requirements.txt", "app/server.py")
STATE_DIR_NAME = ".cache"
LEGACY_DEPS_MARKERS = (".deps_installed", ".deps_req_sha256")
PORT_ENV_VAR = "EVENTCUT_PORT"
NO_BROWSER_ENV_VAR = "EVENTCUT_NO_BROWSER"
