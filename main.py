"""Emit the cat's out-of-office auto-reply as a single line."""

import os
from pathlib import Path

# The reply keeps the polite skeleton of a corporate absence notice,
# then lets feline management fill in the details.
AUTO_REPLY = (
    "Thank you for your email. My human is on vacation until Monday the "
    "28th. I am Acting Manager in her absence. For urgent matters, "
    "contact the dog: he has no authority, but he will be thrilled."
)

# The gate allows at most 200 characters, so the joke has to land fast.
MAX_CHARS = 200


def deliver() -> None:
    if not 1 <= len(AUTO_REPLY) <= MAX_CHARS:
        raise ValueError(f"reply is {len(AUTO_REPLY)} chars, limit {MAX_CHARS}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(AUTO_REPLY, encoding="utf-8")
    print(len(AUTO_REPLY))


if __name__ == "__main__":
    deliver()
