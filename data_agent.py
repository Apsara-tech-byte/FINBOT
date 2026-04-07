import yfinance as yf
import pandas as pd


def fetch_stock_data(ticker: str) -> dict:
    """
    Fetch historical price data and company info from Yahoo Finance.
    Returns history (DataFrame) and info (dict).
    """
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period="1y")

        if hist.empty:
            raise ValueError(f"No data found for ticker: {ticker}")

        info = stock.info

        return {
            "ticker": ticker,
            "history": hist,
            "info": info,
            "company_name": info.get("longName", ticker),
            "sector": info.get("sector", "N/A"),
            "industry": info.get("industry", "N/A"),
            "current_price": info.get("currentPrice") or hist["Close"].iloc[-1],
            "currency": info.get("currency", "USD"),
        }

    except Exception as e:
        raise RuntimeError(f"Data fetch failed for {ticker}: {e}")
