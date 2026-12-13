"""LlamaIndex FunctionTool factories for Suprsonic Search, Scrape, and Enrichment."""

from __future__ import annotations

import json
from llama_index.core.tools import FunctionTool

from .reader import SuprsonicWebReader


def get_suprsonic_tools() -> list[FunctionTool]:
    reader = SuprsonicWebReader()

    def search_web(query: str, mode: str = "serp", num_results: int = 5) -> str:
        """Search Google Web, News, or Maps ($3/1k SERP)."""
        return json.dumps(reader._post("/v1/search", {"query": query, "mode": mode, "num_results": num_results}).get("data"))[:5000]

    def scrape_markdown(url: str, mode: str = "fast") -> str:
        """Scrape a URL to clean Markdown ($1/1k fast, $5/1k JS)."""
        return json.dumps(reader._post("/v1/scrape", {"url": url, "mode": mode, "output": "markdown"}).get("data"))[:5000]

    def enrich_company(domain: str) -> str:
        """Enrich a company by domain ($10/1k)."""
        return json.dumps(reader._post("/v1/companies/find", {"domain": domain}).get("data"))[:5000]

    return [
        FunctionTool.from_defaults(fn=search_web),
        FunctionTool.from_defaults(fn=scrape_markdown),
        FunctionTool.from_defaults(fn=enrich_company),
    ]
