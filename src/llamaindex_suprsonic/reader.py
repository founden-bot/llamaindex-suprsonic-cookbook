"""LlamaIndex Document reader powered by Suprsonic Search and Markdown Scrape."""

from __future__ import annotations

import os
from typing import Any

import httpx
from llama_index.core.schema import Document

BASE_URL = "https://suprsonic.ai"
UA = "llamaindex-suprsonic-cookbook/0.1.0"


class SuprsonicWebReader:
    """Fetch clean Markdown Documents from URLs or live Google queries on one Suprsonic key."""

    def __init__(self, api_key: str | None = None, base_url: str = BASE_URL) -> None:
        self.api_key = (api_key or os.environ.get("SUPRSONIC_API_KEY", "")).strip()
        if not self.api_key:
            raise ValueError("Set SUPRSONIC_API_KEY (25 free credits at https://suprsonic.ai/get-api-key).")
        self.base_url = base_url.rstrip("/")

    def _post(self, path: str, payload: dict[str, Any]) -> dict[str, Any]:
        with httpx.Client(timeout=45.0) as client:
            r = client.post(
                f"{self.base_url}{path}",
                headers={"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json", "User-Agent": UA},
                json=payload,
            )
            r.raise_for_status()
            return r.json()

    def load_urls(self, urls: list[str], mode: str = "fast") -> list[Document]:
        docs: list[Document] = []
        for url in urls:
            res = self._post("/v1/scrape", {"url": url, "mode": mode, "output": "markdown"})
            data = res.get("data") or {}
            content = str(data.get("content") or "")
            if content:
                docs.append(
                    Document(
                        text=content,
                        metadata={
                            "source_url": url,
                            "title": data.get("title") or "",
                            "mode": mode,
                            "provider": "suprsonic",
                        },
                    )
                )
        return docs

    def load_query(self, query: str, num_results: int = 3, scrape_mode: str = "fast") -> list[Document]:
        res = self._post("/v1/search", {"query": query, "mode": "serp", "num_results": num_results})
        urls = [item["url"] for item in (res.get("data") or {}).get("organic_results", []) if item.get("url")]
        return self.load_urls(urls[:num_results], mode=scrape_mode)
