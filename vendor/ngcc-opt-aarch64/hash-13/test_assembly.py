#!/usr/bin/env python3
"""Run the owned nibble-hash differential suite for both Juzi parameters."""
from pathlib import Path
import runpy
import sys

sys.argv.extend(["--id", "hash-13"])
runpy.run_path(str(Path(__file__).parent.parent / "hash-03/test_assembly.py"),
              run_name="__main__")
