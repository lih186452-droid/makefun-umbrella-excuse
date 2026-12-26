from pathlib import Path

expected = "My spring was factory-rated for exactly 100 pops, and you burned number 99 making your nephew laugh on Thanksgiving, so Thursday's 8 AM deluge is on you."
source = Path(__file__).with_name("main.py").read_text(encoding="utf-8")
assert f'"{expected}"' in source
assert len(expected) <= 200
print("OK")
