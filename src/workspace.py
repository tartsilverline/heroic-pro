# Heroic (v2.4.6) — Portable Workspace Helper (build d636c260)
import json
import os
import platform

APP_METADATA = {
    "name": "Heroic",
    "version": "v2.4.6",
    "build_id": "d636c260",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
