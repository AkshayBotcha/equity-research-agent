import yfinance as yf

def get_news(ticker):
    stock = yf.Ticker(ticker)
    news = stock.news

    headlines = []
    for n in news[:5]:
        if "title" in n:
            headlines.append(n["title"])

    return headlines