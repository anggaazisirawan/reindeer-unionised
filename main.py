"""A gift tag with a labour dispute behind it.

The tag is addressed to whoever finds it, signed by a retired
Santa, and the delivery problem is handed over in the last
clause: the reindeer have unionised.
"""

import os

TAG = (
    "To: whoever finds this. From: Santa (retired). "
    "The reindeer unionised, so delivery is now your problem."
)
LIMIT = 120


def tie_the_tag():
    if not 1 <= len(TAG) <= LIMIT:
        raise ValueError(f"tag is {len(TAG)} chars, limit {LIMIT}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TAG + "\n")
    with open(path, encoding="utf-8") as handle:
        assert handle.read().strip() == TAG
    return path


if __name__ == "__main__":
    print("tag under the tree:", tie_the_tag(), len(TAG), "chars")
