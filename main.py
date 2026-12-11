"""Write the Letter a Friend Needs After Their First Crypto Mistake."""

from os import environ
from pathlib import Path


LETTER = """Dear Sam,

You said you deleted "Which network?" from our chat because it sounded stupid. Then your first crypto transfer went missing.

I once lost money after typing "got it" when I didn't. I remember how hard it was to tell anyone.

A question doesn't have to sound clever to be worth asking before you send money. You can learn this; you don't have to act as if you already know.

I'm sorry about the money. Tonight, send me the question you deleted. I'll put the kettle on, and we can start there.

Love,
Jo"""


if __name__ == "__main__":
    output_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(LETTER.encode("utf-8"))
