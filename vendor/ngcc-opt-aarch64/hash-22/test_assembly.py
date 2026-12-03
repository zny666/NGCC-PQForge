#!/usr/bin/env python3
"""Run all Pavelor differential cases and frozen KAT files."""
from pathlib import Path
import runpy
import sys

sys.argv.extend(["--id", "hash-22"])
runpy.run_path(str(Path(__file__).resolve().parents[1] / "hash-35/test_assembly.py"),
               run_name="__main__")
