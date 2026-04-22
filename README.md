# Binance Futures Trading Bot (Testnet)

This is a simple Python CLI project that connects to the Binance Futures Testnet and places market and limit orders.

I built this as part of a trading bot assignment to practice working with APIs, CLI tools, and basic system design.

---

## What this project does

- Places MARKET orders (BUY / SELL)
- Places LIMIT orders (BUY / SELL)
- Takes inputs from command line
- Connects to Binance Futures Testnet API
- Shows order response (order id, status, etc.)
- Logs requests and errors into a file

---

## Project structure
trading_bot/
│
├── bot/
│ ├── client.py # Binance API connection
│ ├── orders.py # order execution logic
│ ├── validators.py # input checks
│ ├── logging_config.py
│
├── cli.py # main entry point
├── .env # API keys (not pushed)
├── trading_bot.log # logs file
└── README.md

---

## Setup

### 1. Install dependencies

```bash id="k3m9qz"
pip install -r requirements.txt

2. Add API keys
Create a .env file:
BINANCE_API_KEY=your_key_here
BINANCE_API_SECRET=your_secret_here
These keys should be from Binance Futures Testnet:
https://testnet.binancefuture.com

How to run
Market order example
python3 cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Limit order example
python3 cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 76000

Example output
Order Request Summary
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.001

Order Placed Successfully!
Order ID: 123456789
Status: NEW

Logging

All API calls and responses are stored in:
trading_bot.log
This includes:
-Requests sent to Binance
-Responses from API
-Errors (if any)

Notes
-This project uses Binance Futures Testnet only
-No real money is involved
-Orders may stay in NEW state if not matched in order book

What I learned
-Working with REST APIs
-Handling authentication using API keys
-Building CLI tools in Python
-Basic error handling and logging

Status
✔ Market orders working
✔ Limit orders working
✔ API integration working
✔ CLI working
✔ Logging working