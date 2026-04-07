import requests
import os


NEWS_API_KEY = os.getenv("NEWS_API_KEY", "your_news_api_key")


def fetch_news(company_name: str, ticker: str, max_articles: int = 5) -> list[dict]:
    """
    Fetch recent news headlines from NewsAPI for a given company.
    Falls back to ticker symbol if company name returns no results.
    """
    def _query(q: str):
        url = "https://newsapi.org/v2/everything"
        params = {
            "q": q,
            "apiKey": NEWS_API_KEY,
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": max_articles,
        }
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        return resp.json().get("articles", [])

    articles = _query(company_name) or _query(ticker)

    return [
        {
            "title": a.get("title", ""),
            "description": a.get("description", ""),
            "source": a.get("source", {}).get("name", ""),
            "published_at": a.get("publishedAt", ""),
            "url": a.get("url", ""),
        }
        for a in articles[:max_articles]
        if a.get("title") and "[Removed]" not in a.get("title", "")
    ]
