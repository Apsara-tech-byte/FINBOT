import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", "your_openai_key"))


def analyze_sentiment(news_articles: list[dict]) -> str:
    """
    Use GPT to summarize the overall sentiment from news headlines.
    """
    if not news_articles:
        return "No recent news available for sentiment analysis."

    headlines = "\n".join(
        f"- {a['title']} ({a['source']})" for a in news_articles
    )

    prompt = f"""Analyze the market sentiment from these recent news headlines.
Provide:
1. Overall sentiment: Positive / Neutral / Negative
2. Key themes (2-3 bullet points)
3. Any notable risks or opportunities mentioned

Headlines:
{headlines}

Keep your response concise and factual."""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
        max_tokens=300,
    )
    return response.choices[0].message.content.strip()


def make_decision(
    ticker: str,
    company_name: str,
    financials: dict,
    sentiment: str,
    current_price: float | None,
) -> dict:
    """
    Core decision agent — combines financial metrics + news sentiment
    and returns a structured Buy/Hold/Sell recommendation.
    """
    financials_str = "\n".join(
        f"  {k}: {v}" for k, v in financials.items() if v is not None
    )

    prompt = f"""You are an expert financial analyst. Analyze the following data for {company_name} ({ticker}) and provide an investment recommendation.

=== FINANCIAL METRICS ===
{financials_str}

=== NEWS SENTIMENT ===
{sentiment}

=== CURRENT PRICE ===
{current_price if current_price else 'N/A'}

Based on this data, provide:
1. Recommendation: Buy / Hold / Sell
2. Confidence: High / Medium / Low
3. Risk Level: Low / Medium / High
4. Summary (3-4 sentences explaining your reasoning)
5. Key positives (2-3 bullet points)
6. Key risks (2-3 bullet points)
7. Suggested time horizon: Short-term (<6 months) / Medium-term (6-18 months) / Long-term (>18 months)

Format your response as:
RECOMMENDATION: <Buy/Hold/Sell>
CONFIDENCE: <High/Medium/Low>
RISK LEVEL: <Low/Medium/High>
TIME HORIZON: <Short/Medium/Long-term>
SUMMARY: <your summary>
POSITIVES:
- ...
RISKS:
- ...

Be objective, data-driven, and acknowledge uncertainty."""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=600,
    )

    raw = response.choices[0].message.content.strip()

    # Parse structured output
    result = {
        "raw": raw,
        "recommendation": _extract(raw, "RECOMMENDATION"),
        "confidence": _extract(raw, "CONFIDENCE"),
        "risk_level": _extract(raw, "RISK LEVEL"),
        "time_horizon": _extract(raw, "TIME HORIZON"),
    }
    return result


def _extract(text: str, key: str) -> str:
    for line in text.splitlines():
        if line.upper().startswith(key + ":"):
            return line.split(":", 1)[1].strip()
    return "N/A"
