"""data/exclude.json — 강의안이 아닌 파일 ID 목록. 빌드·동기화 때 모두 무시한다."""
from __future__ import annotations

import json
from pathlib import Path

EXCLUDE = Path(__file__).resolve().parent.parent / "data" / "exclude.json"


def excluded_ids() -> set[str]:
    if not EXCLUDE.exists():
        return set()
    return {f["id"] for f in json.loads(EXCLUDE.read_text(encoding="utf-8")).get("files", [])}


def drop_excluded(files: list[dict], key: str = "id") -> list[dict]:
    ex = excluded_ids()
    return [f for f in files if f[key] not in ex]
