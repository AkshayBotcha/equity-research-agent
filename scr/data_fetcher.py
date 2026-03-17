import yfinance as yf

def get_stock_info(ticker):
    stock = yf.Ticker(ticker)
    info = stock.info

    data = {
        "name": info.get("longName"),
        "sector": info.get("sector"),
        "market_cap": info.get("marketCap"),
        "pe_ratio": info.get("trailingPE"),
        "revenue": info.get("totalRevenue"),
        "profit": info.get("netIncomeToCommon"),
    }

    return data


def get_stock_history(ticker):
    stock = yf.Ticker(ticker)
    return stock.history(period="1y")