def analyze_financials(info: dict) -> dict:
    """
    Extract and compute key financial metrics from yfinance info dict.
    Returns a structured dict with all metrics and a simple risk label.
    """
    pe = info.get("trailingPE")
    eps = info.get("trailingEps")
    fwd_pe = info.get("forwardPE")
    rev_growth = info.get("revenueGrowth")
    earnings_growth = info.get("earningsGrowth")
    debt_to_equity = info.get("debtToEquity")
    roe = info.get("returnOnEquity")
    profit_margin = info.get("profitMargins")
    market_cap = info.get("marketCap")
    beta = info.get("beta")
    div_yield = info.get("dividendYield")
    fifty_two_week_high = info.get("fiftyTwoWeekHigh")
    fifty_two_week_low = info.get("fiftyTwoWeekLow")
    current_price = info.get("currentPrice")

    # Simple risk scoring
    risk_score = 0
    if pe and pe > 40:
        risk_score += 2
    elif pe and pe > 25:
        risk_score += 1
    if beta and beta > 1.5:
        risk_score += 2
    elif beta and beta > 1.2:
        risk_score += 1
    if debt_to_equity and debt_to_equity > 100:
        risk_score += 2
    elif debt_to_equity and debt_to_equity > 60:
        risk_score += 1

    risk_label = "Low" if risk_score <= 1 else ("Medium" if risk_score <= 3 else "High")

    return {
        "PE Ratio (Trailing)": round(pe, 2) if pe else None,
        "PE Ratio (Forward)": round(fwd_pe, 2) if fwd_pe else None,
        "EPS": round(eps, 2) if eps else None,
        "Revenue Growth (YoY)": f"{round(rev_growth * 100, 2)}%" if rev_growth else None,
        "Earnings Growth": f"{round(earnings_growth * 100, 2)}%" if earnings_growth else None,
        "Profit Margin": f"{round(profit_margin * 100, 2)}%" if profit_margin else None,
        "Return on Equity": f"{round(roe * 100, 2)}%" if roe else None,
        "Debt-to-Equity": round(debt_to_equity, 2) if debt_to_equity else None,
        "Beta": round(beta, 2) if beta else None,
        "Dividend Yield": f"{round(div_yield * 100, 2)}%" if div_yield else None,
        "Market Cap": market_cap,
        "52-Week High": fifty_two_week_high,
        "52-Week Low": fifty_two_week_low,
        "Current Price": current_price,
        "Risk Score": risk_label,
    }
