import os

TEXT = "Pocket Lint Appreciation Day: empty one pocket, admire the tiny grey harvest, then throw it away with ceremony."
assert 1 <= len(TEXT) <= 140 and "\n" not in TEXT
# Gate: holiday name plus a doable one-line celebration, inside 140 chars.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
