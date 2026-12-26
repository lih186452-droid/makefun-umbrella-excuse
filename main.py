from pathlib import Path

line = "My spring was factory-rated for exactly 100 pops, and you burned number 99 making your nephew laugh on Thanksgiving, so Thursday's 8 AM deluge is on you."
assert len(line) <= 200
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")
