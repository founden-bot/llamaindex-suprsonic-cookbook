"""Load live web pages into LlamaIndex Documents using SuprsonicWebReader."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from llamaindex_suprsonic.reader import SuprsonicWebReader


if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) or "LlamaIndex web scraping RAG 2026"
    reader = SuprsonicWebReader()
    docs = reader.load_query(query, num_results=3, scrape_mode="fast")
    for idx, doc in enumerate(docs, 1):
        print(f"[{idx}] {doc.metadata.get('title')} ({doc.metadata.get('source_url')}) -> {len(doc.text)} chars")
