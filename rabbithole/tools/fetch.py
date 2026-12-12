from datetime import datetime, timezone

import requests
import trafilatura

HEADERS = {"User-Agent": "Mozilla/5.0 (RabbitHole research project)"}


def fetch_page(url: str, max_chars: int = 8000) -> dict:
    try:
        resp = requests.get(url, headers=HEADERS, timeout=15)
        resp.raise_for_status()
    except requests.RequestException as e:
        raise RuntimeError(f"Could not fetch {url}: {e}") from e

    text = trafilatura.extract(resp.text) or ""
    meta = trafilatura.extract_metadata(resp.text)

    return {
        "url": url,
        "title": meta.title if meta and meta.title else "",
        "date": meta.date if meta and meta.date else None,
        "text": text[:max_chars],
        "fetched_at": datetime.now(timezone.utc).isoformat(),
    }