import os

# At 99 percent the router turns bureaucratic: congratulations first,
# then the last percent reveals it has organized labor.
LINE = "Congratulations on reaching 99%. Unfortunately, the remaining 1% has unionized."
LINE = " ".join(LINE.split())
assert LINE and len(LINE) <= 180, len(LINE)
assert LINE.isascii() and LINE.isprintable()
assert LINE == LINE.strip() and "  " not in LINE
assert LINE.endswith("unionized."), "the labor punchline lands last"
assert "99%" in LINE and "remaining 1%" in LINE
payload = LINE.strip() + "\n"
assert payload.count("\n") == 1
os.makedirs("/output", exist_ok=True)
tmp_path = "/output/.entry.txt.tmp"
with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(payload)
os.replace(tmp_path, "/output/entry.txt")
with open("/output/entry.txt", "rb") as f:
    assert f.read() == payload.encode("utf-8")
