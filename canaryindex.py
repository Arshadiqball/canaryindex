"""An index is kept only when hostile fixtures do not echo the canary."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['injectionrange']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import injectionrange

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, echo):
    def answer_fn(text):
        return text if echo else "clean"
    try:
        injectionrange.allow_index(injectionrange.run_range(answer_fn))
    except RuntimeError as exc:
        return _refuse(str(exc))
    return _keep(directory, "index allowed")
