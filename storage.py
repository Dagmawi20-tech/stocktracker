# storage.py
import json
import os

WATCHLIST_FILE = "watchlist.json"
ALERTS_FILE    = "alerts.json"

def load_watchlist():
    if not os.path.exists(WATCHLIST_FILE):
        return ["AAPL", "TSLA", "GOOGL"]  # your default stocks
    with open(WATCHLIST_FILE) as f:
        return json.load(f)

def save_watchlist(watchlist):
    with open(WATCHLIST_FILE, "w") as f:
        json.dump(watchlist, f, indent=2)

def add_stock(symbol):
    watchlist = load_watchlist()
    symbol    = symbol.upper()
    if symbol not in watchlist:
        watchlist.append(symbol)
        save_watchlist(watchlist)
        return True
    return False  # already in watchlist

def remove_stock(symbol):
    watchlist = load_watchlist()
    symbol    = symbol.upper()
    if symbol in watchlist:
        watchlist.remove(symbol)
        save_watchlist(watchlist)
        return True
    return False  # not found

def load_alerts():
    if not os.path.exists(ALERTS_FILE):
        return []
    with open(ALERTS_FILE) as f:
        return json.load(f)

def save_alerts(alerts):
    with open(ALERTS_FILE, "w") as f:
        json.dump(alerts, f, indent=2)

def add_alert(symbol, target, direction):
    """
    direction: 'above' or 'below'
    e.g. alert me when AAPL goes above 200
    """
    alerts = load_alerts()
    alerts.append({
        "symbol":    symbol.upper(),
        "target":    target,
        "direction": direction
    })
    save_alerts(alerts)

def remove_alert(symbol):
    alerts  = load_alerts()
    updated = [a for a in alerts if a["symbol"] != symbol.upper()]
    save_alerts(updated)