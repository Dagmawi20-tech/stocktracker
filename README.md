# 📈 Stock Tracker

A terminal-based stock price tracker built from scratch in Python. Track live stock prices, set price alerts, view historical charts, and get automatic price refreshes — all from your terminal. No API key needed, powered by Yahoo Finance.

---

## Getting Started

These instructions will get you a copy of the project up and running on your local machine for development and testing purposes.

---

## Prerequisites

What you need to install before running the app:

- Python 3.8 or higher
- pip3

Check if you have Python installed:

```bash
python3 --version
```

Install the required libraries:

```bash
pip3 install rich yfinance
```

---

## Installing

A step by step guide to get the app running on your machine.

**1. Clone the repository**

```bash
git clone https://github.com/Dagmawi20-tech/stocktracker.git
```

**2. Navigate into the project folder**

```bash
cd stocktracker
```

**3. Install dependencies**

```bash
pip3 install rich yfinance
```

**4. Run the app**

```bash
python3 main.py
```

You should see this:

```
📈  Stock Tracker
Track live stock prices from your terminal
Powered by Yahoo Finance — no API key needed
Type help to see all commands
```

**5. View your default watchlist**

The app starts with Apple, Tesla, and Google loaded automatically:

```
┌────────┬──────────┬────────┬────────┬──────────┐
│ Symbol │ Price    │ Change │ %      │ Time     │
├────────┼──────────┼────────┼────────┼──────────┤
│ AAPL   │ $309.27  │ ▲ 3.27 │ 1.07%  │ 02:10 PM │
│ TSLA   │ $427.76  │ ▲ 9.37 │ 2.24%  │ 02:10 PM │
│ GOOGL  │ $383.88  │ ▼ 5.38 │ -1.38% │ 02:10 PM │
└────────┴──────────┴────────┴────────┴──────────┘
```

**6. Add a stock to your watchlist**

```
You: add MSFT
  > Added MSFT to watchlist ✅
```

**7. View a price chart**

```
You: chart AAPL 1mo
```

---

## Running the Tests

You can manually test the core features by running these commands after launch.

### Live price test

```
You: refresh
```

Expected output — updated price table with current prices and timestamp.

### Add and remove test

```
You: add MSFT
You: remove MSFT
```

Expected output:

```
Added MSFT to watchlist ✅
Removed MSFT from watchlist.
```

### Chart test

```
You: chart TSLA 3mo
```

Expected output — a green bar chart showing Tesla's price over the last 3 months with high and low labels.

### Alert test

```
You: alert AAPL above 400
You: alerts
```

Expected output:

```
🔔 Alert set: notify when AAPL goes above $400.0

🔔 Active Alerts
┌────────┬───────────┬─────────┐
│ Symbol │ Direction │ Target  │
├────────┼───────────┼─────────┤
│ AAPL   │ above     │ $400.0  │
└────────┴───────────┴─────────┘
```

### Auto refresh test

The app automatically refreshes prices every 60 seconds in the background. You will see:

```
Auto refreshing...
```

followed by an updated price table without any input from you.

---

## Deployment

To make Stock Tracker launchable from anywhere on your Mac, add an alias to your shell config:

```bash
echo 'alias stocks="python3 ~/stocktracker/main.py"' >> ~/.zshrc
source ~/.zshrc
```

Now launch it from any terminal window by typing:

```bash
stocks
```

---

## Commands

| Command | Example | Description |
|---|---|---|
| refresh | `refresh` | Fetch latest prices |
| add | `add MSFT` | Add stock to watchlist |
| remove | `remove MSFT` | Remove stock from watchlist |
| chart | `chart AAPL 3mo` | Show price chart |
| alert | `alert TSLA above 500` | Set a price alert |
| alerts | `alerts` | View all active alerts |
| removealert | `removealert TSLA` | Delete an alert |
| help | `help` | Show all commands |
| quit | `quit` | Exit the app |

Chart periods: `1d` `5d` `1mo` `3mo` `6mo` `1y`

---

## Built With

* [Python](https://www.python.org/) - Core language
* [Rich](https://github.com/Textualize/rich) - Terminal UI and colored output
* [yfinance](https://github.com/ranaroussi/yfinance) - Yahoo Finance API wrapper

---

## Versioning

* **v1.0** — Core app: live prices, watchlist, colored table
* **v1.1** — Price alerts and alert management
* **v1.2** — Historical price charts in the terminal
* **v1.3** — Auto refresh every 60 seconds in the background

---

## Authors

* **Dagmawi Mengistu** — Built this project from scratch as a Python learning project

---

## Acknowledgments

* Built with guidance from Claude (Anthropic)
* Powered by [yfinance](https://github.com/ranaroussi/yfinance) and Yahoo Finance
* Thanks to the Rich open source community
