# alerts.py
from storage import load_alerts, remove_alert

def check_alerts(prices):
    """
    Check if any price alerts have been triggered.
    prices: list of price dicts from tracker.get_prices()
    Returns a list of triggered alerts.
    """
    alerts    = load_alerts()
    triggered = []

    for alert in alerts:
        for stock in prices:
            if stock["symbol"] == alert["symbol"]:
                price     = stock["price"]
                target    = alert["target"]
                direction = alert["direction"]

                if direction == "above" and price >= target:
                    triggered.append({
                        "symbol":    stock["symbol"],
                        "price":     price,
                        "target":    target,
                        "direction": direction
                    })
                elif direction == "below" and price <= target:
                    triggered.append({
                        "symbol":    stock["symbol"],
                        "price":     price,
                        "target":    target,
                        "direction": direction
                    })

    # Remove triggered alerts so they don't fire again
    for t in triggered:
        remove_alert(t["symbol"])

    return triggered