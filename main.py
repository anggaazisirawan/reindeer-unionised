"""Gift tag, found under the tree. Santa has retired; handle with care."""

import os
from pathlib import Path

TAG = {
    "to": "whoever finds this",
    "from": "Santa (retired)",
    "note": "The reindeer unionised, so delivery is now your problem.",
}
TAG_LIMIT = 120


def render_tag() -> str:
    rendered = f"To: {TAG['to']}. From: {TAG['from']}. {TAG['note']}"
    assert len(rendered) <= TAG_LIMIT, len(rendered)
    return rendered


def deliver_tag() -> None:
    """Leave the tag where the harness expects to find it."""
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes((render_tag() + "\n").encode("utf-8"))


if __name__ == "__main__":
    deliver_tag()
