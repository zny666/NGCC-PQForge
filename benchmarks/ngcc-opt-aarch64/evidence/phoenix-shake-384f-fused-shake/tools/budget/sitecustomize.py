"""Use four slots for new Python coordinators."""
import os

if os.environ.get("PQF_THREE_SLOT_BUDGET"):
    from budget import BUDGET, install
    if os.environ["PQF_THREE_SLOT_BUDGET"] != str(BUDGET):
        raise RuntimeError("foreign budget")
    install()
