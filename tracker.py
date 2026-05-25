# tracker.py
import yfinance as yf
from datetime import datetime

def get_price(symbol):
    """Fetch the current price and info for a stock symbol"""
    try:
        ticker = yf.Ticker(symbol)
        data   = ticker.fast_info
        price  = round(data.last_price, 2)
        prev   = round(data.previous_close, 2)
        change = round(price - prev, 2)
        pct    = round((change / prev) * 100, 2)
        return {
            "symbol":   symbol.upper(),
            "price":    price,
            "prev":     prev,
            "change":   change,
            "pct":      pct,
            "time":     datetime.now().strftime("%I:%M %p")
        }
    except Exception:
        return None

def get_prices(symbols):
    """Fetch prices for a list of symbols"""
    results = []
    for symbol in symbols:
        data = get_price(symbol)
        if data:
            results.append(data)
    return results

def get_history(symbol, period="1mo"):
    """
    Fetch historical prices for a symbol.
    period options: 1d, 5d, 1mo, 3mo, 6mo, 1y
    """
    try:
        ticker = yf.Ticker(symbol)
        hist   = ticker.history(period=period)
        return hist
    except Exception:
        return None