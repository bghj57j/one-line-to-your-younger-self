from pathlib import Path
import os

# Preserve the chosen sentence exactly as the entry payload.
LINE = "The blue button on your first school shirt is crooked because Ma sewed it on in the dark; tell her you noticed."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
with (output_dir / "entry.txt").open("w", encoding="utf-8", newline="") as entry_file:
    entry_file.write(LINE)
