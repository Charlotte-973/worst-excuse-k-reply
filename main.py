import os

TEXT = "I typed a three-paragraph reply, read it back, and realized it was just k in a trench coat, so I sent the k."

assert 1 <= len(TEXT) <= 280

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(TEXT)
os.chmod(path, 0o644)
