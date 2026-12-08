import os
from pathlib import Path

LINE = "Bloom the seasoning packet in crackling garlic-chili oil, whisk in starchy noodle water until glossy, then splash in black vinegar for a numbing, fragrant, restaurant-deep broth."

assert 1 <= len(LINE) <= 180
assert "\n" not in LINE

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
