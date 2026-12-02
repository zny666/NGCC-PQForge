#!/usr/bin/env python3
"""Collect full public NGCC comments, including non-JavaScript replies."""
import argparse
import concurrent.futures
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import urllib.request
from urllib.parse import urljoin
from bs4 import BeautifulSoup


def extract(html, url):
    soup = BeautifulSoup(html, "html.parser")
    messages = []
    for header in soup.select(".email-header[id]"):
        body = header.find_next_sibling(class_="email-body")
        if body is None:
            continue
        author = header.select_one(".email-author")
        date = header.select_one(".email-date")
        time = header.select_one(".time span[title]")
        info = body.find_next_sibling(class_="email-info")
        permalink = info.select_one('a[href*="/message/"]') if info else None
        links = body.select("a[href]") + (info.select("a[href*='/attachment/']") if info else [])
        messages.append({
            "id": header["id"], "author": author.get_text(" ", strip=True) if author else None,
            "date": date.get_text(" ", strip=True) if date else None,
            "sender_time": time.get("title") if time else None,
            "url": urljoin(url, permalink["href"]) if permalink else url,
            "text": body.get_text("\n", strip=True),
            "links": sorted({urljoin(url, link["href"]) for link in links}),
        })
    details = soup.select_one(".thread-overview-details")
    count = re.search(r"(\d+)\s+comments?", details.get_text(" ", strip=True)) if details else None
    expected = int(count[1]) if count else None
    return messages, expected


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inventory", type=Path, default=Path(__file__).resolve().parents[1] / "metadata/ngcc/candidates.json")
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--workers", type=int, default=6)
    p.add_argument("--only", nargs="*")
    p.add_argument("--refresh", action="store_true")
    a = p.parse_args()
    a.output.mkdir(parents=True, exist_ok=True)
    rows = json.loads(a.inventory.read_text())["candidates"]
    rows = [r for r in rows if r["included"] and (not a.only or r["id"] in a.only)]

    def fetch(row):
        url = row["official_forum"] + "?noscript"
        path = a.output / (row["id"] + ".html")
        try:
            if a.refresh or not path.exists():
                request = urllib.request.Request(url, headers={"User-Agent": "PQForge source compatibility research"})
                with urllib.request.urlopen(request, timeout=40) as response:
                    data = response.read()
                path.write_bytes(data)
            else:
                data = path.read_bytes()
            messages, expected = extract(data.decode("utf-8", errors="replace"), url)
            result = {"id": row["id"], "name": row["name"], "type": row["type"], "url": url,
                      "sha256": hashlib.sha256(data).hexdigest(), "messages": messages,
                      "expected_comments": expected,
                      # The displayed counter can exclude nested replies.
                      "complete": bool(messages) and expected is not None and len(messages) >= expected + 1}
            text = "\n\n".join(f"{m['author']} | {m['sender_time']} | {m['url']}\n{m['text']}\n"
                               + "\n".join(m["links"]) for m in messages)
            (a.output / (row["id"] + ".txt")).write_text(text)
            print(f"{row['id']}: messages={len(messages)}, complete={result['complete']}", flush=True)
            return result
        except Exception as error:
            print(f"{row['id']}: fetch failed: {error}", flush=True)
            return {"id": row["id"], "name": row["name"], "url": url, "complete": False, "error": str(error)}

    with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool:
        results = list(pool.map(fetch, rows))
    (a.output / "forum.json").write_text(json.dumps({
        "collected_at": datetime.now(timezone.utc).isoformat(), "candidates": results,
    }, ensure_ascii=False, indent=2) + "\n")
    print(f"Complete threads: {sum(r['complete'] for r in results)}/{len(results)}")


if __name__ == "__main__":
    main()
