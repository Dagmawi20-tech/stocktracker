# main.py
from rich.console import Console
from rich.table import Table
from rich import box
from rich.panel import Panel
from rich.text import Text
from tracker import get_prices, get_history
from storage import load_watchlist, add_stock, remove_stock, add_alert, remove_alert
from alerts import check_alerts
import threading
import time

console = Console()

def draw_table(prices):
    table = Table(
        title="📈 Stock Tracker",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold green",
        title_style="bold green"
    )
    table.add_column("Symbol", style="bold white", width=8)
    table.add_column("Price",  style="cyan",       width=10)
    table.add_column("Change", width=10)
    table.add_column("%",      width=8)
    table.add_column("Time",   style="dim",        width=10)

    for s in prices:
        change = s["change"]
        pct    = s["pct"]
        color  = "green" if change >= 0 else "red"
        arrow  = "▲" if change >= 0 else "▼"
        table.add_row(
            s["symbol"],
            f"${s['price']}",
            f"[{color}]{arrow} {abs(change)}[/{color}]",
            f"[{color}]{pct}%[/{color}]",
            s["time"]
        )

    console.print()
    console.print(table)
    console.print()

def draw_chart(symbol, period="1mo"):
    hist = get_history(symbol, period)
    if hist is None or hist.empty:
        console.print(f"  [red]No history found for {symbol}[/red]\n")
        return

    closes = hist["Close"].tolist()
    dates  = [str(d)[:10] for d in hist.index.tolist()]

    # Normalize to chart height
    min_p  = min(closes)
    max_p  = max(closes)
    height = 10
    width  = min(len(closes), 60)
    step   = max(1, len(closes) // width)
    sample = closes[::step][:width]

    console.print(f"\n  [bold green]📊 {symbol} — {period} chart[/bold green]")
    console.print(f"  [dim]High: ${round(max_p, 2)}   Low: ${round(min_p, 2)}[/dim]\n")

    for h in range(height, 0, -1):
        row = "  "
        for price in sample:
            normalized = (price - min_p) / (max_p - min_p) if max_p != min_p else 0.5
            bar_height = int(normalized * height)
            if bar_height >= h:
                row += "[green]█[/green]"
            else:
                row += " "
        console.print(row)

    console.print(f"  [dim]{'─' * width}[/dim]")
    console.print(f"  [dim]{dates[0]}{'':>30}{dates[-1]}[/dim]\n")

def show_alerts():
    from storage import load_alerts
    alerts = load_alerts()
    if not alerts:
        console.print("\n  [yellow]No alerts set.[/yellow]\n")
        return
    table = Table(
        title="🔔 Active Alerts",
        box=box.ROUNDED,
        header_style="bold yellow",
        title_style="bold yellow"
    )
    table.add_column("Symbol",    style="bold white", width=8)
    table.add_column("Direction", style="cyan",       width=10)
    table.add_column("Target",    style="green",      width=10)

    for a in alerts:
        table.add_row(
            a["symbol"],
            a["direction"],
            f"${a['target']}"
        )
    console.print()
    console.print(table)
    console.print()

def print_help():
    console.print("""
  [bold green]Commands:[/bold green]
  [white]refresh[/white]          — refresh all prices
  [white]add AAPL[/white]         — add stock to watchlist
  [white]remove AAPL[/white]      — remove stock from watchlist
  [white]chart AAPL[/white]       — show price chart (1 month)
  [white]chart AAPL 3mo[/white]   — show chart for period (1d 5d 1mo 3mo 6mo 1y)
  [white]alert AAPL above 200[/white] — alert when AAPL goes above $200
  [white]alert AAPL below 150[/white] — alert when AAPL drops below $150
  [white]alerts[/white]           — show all active alerts
  [white]removealert AAPL[/white] — remove alert for a stock
  [white]help[/white]             — show this help
  [white]quit[/white]             — exit
    """)

def auto_refresh(interval, stop_event):
    """Refreshes prices every interval seconds in the background"""
    while not stop_event.is_set():
        time.sleep(interval)
        if not stop_event.is_set():
            watchlist = load_watchlist()
            prices    = get_prices(watchlist)
            console.print("\n  [dim]Auto refreshing...[/dim]")
            draw_table(prices)
            triggered = check_alerts(prices)
            for t in triggered:
                console.print(
                    f"  [bold yellow]🔔 ALERT: {t['symbol']} is "
                    f"{'above' if t['direction'] == 'above' else 'below'} "
                    f"${t['target']} — now at ${t['price']}[/bold yellow]\n"
                )
            console.print("[bold green]You:[/bold green] ", end="")

def main():
    console.print(Panel.fit(
        Text("📈  Stock Tracker", style="bold green", justify="center"),
        border_style="green"
    ))
    console.print(Panel.fit(
        Text.assemble(
            ("  Track live stock prices from your terminal\n", "bold white"),
            ("  Powered by Yahoo Finance — no API key needed\n", "dim"),
            ("  Type help to see all commands\n", "dim"),
        ),
        border_style="green"
    ))

    # Load and display watchlist on startup
    console.print("  [dim]Fetching prices...[/dim]")
    watchlist = load_watchlist()
    prices    = get_prices(watchlist)
    draw_table(prices)

    # Start auto refresh thread — every 60 seconds
    stop_event    = threading.Event()
    refresh_thread = threading.Thread(
        target=auto_refresh,
        args=(60, stop_event),
        daemon=True
    )
    refresh_thread.start()
    console.print("  [dim]Auto refresh enabled — prices update every 60 seconds.[/dim]\n")

    while True:
        user = console.input("[bold green]You:[/bold green] ").strip()

        if user.lower() in ("quit", "exit", "q"):
            stop_event.set()
            console.print("\n  [green]Bye! 👋[/green]\n")
            break

        elif user.lower() == "refresh":
            console.print("  [dim]Fetching prices...[/dim]")
            watchlist = load_watchlist()
            prices    = get_prices(watchlist)
            draw_table(prices)
            # Check alerts
            triggered = check_alerts(prices)
            for t in triggered:
                console.print(
                    f"  [bold yellow]🔔 ALERT: {t['symbol']} is "
                    f"{'above' if t['direction'] == 'above' else 'below'} "
                    f"${t['target']} — now at ${t['price']}[/bold yellow]\n"
                )

        elif user.lower().startswith("add "):
            symbol = user[4:].strip().upper()
            if add_stock(symbol):
                console.print(f"  [green]Added {symbol} to watchlist ✅[/green]\n")
            else:
                console.print(f"  [yellow]{symbol} is already in your watchlist.[/yellow]\n")

        elif user.lower().startswith("remove "):
            symbol = user[7:].strip().upper()
            if remove_stock(symbol):
                console.print(f"  [red]Removed {symbol} from watchlist.[/red]\n")
            else:
                console.print(f"  [red]{symbol} not found in watchlist.[/red]\n")

        elif user.lower().startswith("chart "):
            parts  = user.split()
            symbol = parts[1].upper()
            period = parts[2] if len(parts) > 2 else "1mo"
            draw_chart(symbol, period)

        elif user.lower().startswith("alert "):
            parts = user.split()
            if len(parts) == 4:
                symbol    = parts[1].upper()
                direction = parts[2].lower()
                try:
                    target = float(parts[3])
                    add_alert(symbol, target, direction)
                    console.print(
                        f"  [yellow]🔔 Alert set: notify when {symbol} goes "
                        f"{direction} ${target}[/yellow]\n"
                    )
                except ValueError:
                    console.print("  [red]Invalid price. Try: alert AAPL above 200[/red]\n")
            else:
                console.print("  [red]Format: alert AAPL above 200[/red]\n")

        elif user.lower() == "alerts":
            show_alerts()

        elif user.lower().startswith("removealert "):
            symbol = user[12:].strip().upper()
            remove_alert(symbol)
            console.print(f"  [red]Alert removed for {symbol}.[/red]\n")

        elif user.lower() == "help":
            print_help()

        else:
            console.print("  [dim]Unknown command. Type [bold]help[/bold] to see all commands.[/dim]\n")

if __name__ == "__main__":
    main()