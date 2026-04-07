from agents.data_agent import fetch_stock_data
from agents.finance_agent import analyze_financials
from agents.news_agent import fetch_news
from agents.decision_agent import analyze_sentiment, make_decision


def run_pipeline(ticker: str) -> dict:
    """
    Orchestrates all agents in sequence and returns the final report.
    This is the core function called by FastAPI and the Colab notebook.
    """
    print(f"\n[1/5] Fetching stock data for {ticker}...")
    stock_data = fetch_stock_data(ticker)

    print("[2/5] Analyzing financials...")
    financials = analyze_financials(stock_data["info"])

    print("[3/5] Fetching recent news...")
    news = fetch_news(
        company_name=stock_data["company_name"],
        ticker=ticker,
    )

    print("[4/5] Running sentiment analysis...")
    sentiment = analyze_sentiment(news)

    print("[5/5] Generating investment decision...")
    decision = make_decision(
        ticker=ticker,
        company_name=stock_data["company_name"],
        financials=financials,
        sentiment=sentiment,
        current_price=stock_data.get("current_price"),
    )

    return {
        "ticker": ticker,
        "company_name": stock_data["company_name"],
        "sector": stock_data.get("sector"),
        "industry": stock_data.get("industry"),
        "current_price": stock_data.get("current_price"),
        "currency": stock_data.get("currency"),
        "financials": financials,
        "news": news,
        "sentiment": sentiment,
        "decision": decision,
    }
