#!/usr/bin/env python3
"""Record NGCC inclusion status and source provenance without using security scores."""
import argparse
import collections
import csv
import json
from pathlib import Path
import subprocess


def commit(path):
    return subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--harness", type=Path, required=True)
    parser.add_argument("--author-catalog", type=Path, required=True)
    parser.add_argument("--status-scan", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    official = list(csv.DictReader((args.harness / "downloads.csv").open(), delimiter=";"))
    authors = json.loads((args.author_catalog / "provenance/source-catalog.json").read_text())
    authors = {row["id"]: row for row in authors}
    scan = json.loads(args.status_scan.read_text())
    pages = {row["id"]: row["pages"] for row in scan["candidates"]}
    ids = [row["ID"] for row in official]
    if len(ids) != 119 or len(set(ids)) != len(ids):
        raise ValueError("unexpected official first-round candidate inventory")
    entries = []
    for row in official:
        identity = row["ID"]
        author = authors.get(identity, {})
        withdrawn = author.get("withdrawn", False)
        entries.append({
            "id": identity, "type": row["Category"], "name": row["Algorithm"],
            "included": not withdrawn,
            "status": "withdrawn" if withdrawn else "listed_no_public_withdrawal_identified",
            "status_date": scan["date"],
            "official_page": row["PageURL"], "official_archive": row["DownloadURL"],
            "official_forum": row["ForumThread"],
            "page_checks": pages.get(identity, []),
            "withdrawal_catalog_record": author if withdrawn else None,
            "author_revision_available": author.get("source_kind") == "latest-author-revision",
            "author_source_url": author.get("source_url"),
            "author_source_checked_date": author.get("source_checked_date"),
            "reference_source": f"{identity}/",
            "integration_evidence": "verification.json",
        })
    included = collections.Counter(row["type"] for row in entries if row["included"])
    document = {
        "schema": 1, "as_of": scan["date"],
        "selection_rule": "Include listed candidates without an identified withdrawal; do not exclude on vulnerability findings.",
        "implementation_rule": "Reference implementation first; no new SIMD/kernel optimization.",
        "harness_source": "https://github.com/ngcc-dev/ngcc-harness",
        "harness_commit": commit(args.harness),
        "author_catalog_source": "https://github.com/Tongsuo-Project/NGCC-candidates",
        "author_catalog_commit": commit(args.author_catalog),
        "official_notice_urls": [
            "https://www.niccs.org.cn/symmbzyjy/tzgg/pc/content/2100859557292625920/content_2100859557292625920.html",
            "https://www.niccs.org.cn/symmbzyjy/tzgg/pc/content/2100870458917867520/content_2100870458917867520.html",
        ],
        "included_counts": dict(included), "candidates": entries,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(document, ensure_ascii=False, indent=2) + "\n")
    print(f"Recorded {len(entries)} candidates; included {sum(included.values())}: {dict(included)}")


if __name__ == "__main__":
    main()
