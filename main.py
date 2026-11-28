# Copies the pre-built entry.png (drawn by build.py) to $MAKEFUN_OUTPUT_DIR or /output. Stdlib only, no network.
import os
import shutil
from pathlib import Path

shutil.copyfile(Path(__file__).with_name("entry.png"), Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png")
