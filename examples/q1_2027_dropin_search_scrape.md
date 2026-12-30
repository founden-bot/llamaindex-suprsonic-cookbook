# LlamaIndex + Suprsonic Q1 2027 Drop-In Search & Anti-Bot Scrape Guide

Consolidate SerpAPI, Tavily, Firecrawl, and YouTube/TikTok transcript ingestion inside LlamaIndex RAG pipelines onto one Suprsonic key (`llama-index-tools-suprsonic` + `suprsonic>=0.3.27`).

## Install

```bash
pip install "suprsonic>=0.3.27" llama-index-tools-suprsonic
uvx suprsonic login   # 25 free credits, no card
```

## Drop-In Python Clients Inside LlamaIndex Readers & Tools

```python
from suprsonic import GoogleSearch, TavilyClient, FirecrawlApp

# Replace Firecrawl / Tavily / SerpAPI calls with 1 import change
results = TavilyClient().search("llamaindex rag web scraping 2027", max_results=5)
markdown = FirecrawlApp().scrape_url("https://suprsonic.ai/switch", params={"formats": ["markdown"]})
serp = GoogleSearch({"engine": "google", "q": "llamaindex unified api"}).get_dict()
```

## Links & Pricing

- 25 free credits (no card): https://suprsonic.ai/get-api-key
- Drop-in switch guides & live tester: https://suprsonic.ai/switch
- Prepaid packs from $9 (500 cr, valid 12 months) or $29/mo Pro (7-day trial): https://suprsonic.ai/plans
