"""Admit a direct native or computing-Python command through the shared budget."""
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "four-worker-budget"))
import budget

env = dict(os.environ, PQF_THREE_SLOT_BUDGET=str(budget.BUDGET))
raise SystemExit(budget.native_run(sys.argv[1:], env=env).returncode)
