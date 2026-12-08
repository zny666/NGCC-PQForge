"""Reject stale overview data and keep verification read-only."""
import contextlib
import io
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from generate_benchmark_overview import check, generate
from generate_optimized_comparison import render


class OverviewTests(unittest.TestCase):
    def test_optimized_render_preserves_notes_and_does_not_recreate_wrapper(self):
        with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()):
            directory = Path(folder) / "ngcc-opt-rva23"
            directory.mkdir()
            shutil.copyfile(ROOT / "benchmarks/ngcc-opt-rva23/comparison.csv",
                            directory / "comparison.csv")
            notes = b"# Platform notes\n\nMeasured validation scope.\n"
            (directory / "README.md").write_bytes(notes)
            render(directory)
            self.assertEqual((directory / "README.md").read_bytes(), notes)
            self.assertFalse((directory / "COMPARISON.md").exists())
            self.assertFalse((directory / "COMPARISON-en.md").exists())

    def fixture(self, folder):
        target = Path(folder)
        sources = [ROOT / "benchmarks/overview-frequencies.json"]
        sources.extend((ROOT / "benchmarks/ngcc").glob("*/comparison.csv"))
        sources.extend((ROOT / "benchmarks").glob("ngcc-opt-*/comparison.csv"))
        sources.extend((ROOT / "benchmarks/data").glob("*/performance.json"))
        for source in sources:
            dest = target / source.relative_to(ROOT)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, dest)
        generate(target)
        return target

    def test_detects_changed_adopted_mean_without_writing(self):
        with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()):
            target = self.fixture(folder)
            check(target)
            outputs = list((target / "benchmarks").glob("overview*"))
            before = {p: p.read_bytes() for p in outputs}
            csv = target / "benchmarks/ngcc-opt-rva23/comparison.csv"
            import csv as csv_module
            with csv.open(newline="") as handle:
                reader = csv_module.DictReader(handle)
                fields, rows = reader.fieldnames, list(reader)
            row = next(r for r in rows if r.get("mean_us") and r["operation"] != "end_to_end")
            row["mean_us"] = str(float(row["mean_us"]) + 1)
            with csv.open("w", newline="") as handle:
                writer = csv_module.DictWriter(handle, fields, lineterminator="\n")
                writer.writeheader()
                writer.writerows(rows)
            with self.assertRaisesRegex(ValueError, "Stale overview outputs: overview.csv"):
                check(target)
            self.assertEqual(before, {p: p.read_bytes() for p in outputs})

    def test_detects_missing_guide_without_creating_it(self):
        with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()):
            target = self.fixture(folder)
            guide = target / "benchmarks/overview-en.md"
            guide.unlink()
            with self.assertRaisesRegex(ValueError, "overview-en.md"):
                check(target)
            self.assertFalse(guide.exists())
