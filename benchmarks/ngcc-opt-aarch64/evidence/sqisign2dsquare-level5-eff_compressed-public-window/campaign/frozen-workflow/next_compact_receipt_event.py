"""Render the existing exit-event observers concisely after they return."""
import contextlib
import io
import json
import sys


def main():
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        if len(sys.argv) > 1:
            from next_pike_recovery_receipt_event import main as observe
            observe(sys.argv[1])
        else:
            from next_wave_completed_phase_milestone import main as observe
            observe()
    remaining = buffer.getvalue().strip()
    records = []
    decoder = json.JSONDecoder()
    while remaining:
        record, end = decoder.raw_decode(remaining)
        records.append(record)
        remaining = remaining[end:].strip()
    final = records[-1]
    if "completed_phases" in final:
        final = dict(completed_phases=final["completed_phases"],
            planned_phases=final["planned_phases"],
            completed_jobs=len(final["all_phase_receipts_present_for_jobs"]),
            completed_job_names=final["all_phase_receipts_present_for_jobs"],
            failed_jobs=sorted({r["job"] for r in final["completed_failed_phases"]}),
            newly_completed=final["newly_completed_phases"])
    print(json.dumps(final, indent=2), flush=True)


if __name__ == "__main__":
    main()
