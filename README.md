# Binance Futures Trading Bot (Testnet)

A Python-based CLI trading bot for placing MARKET and LIMIT orders on Binance Futures Testnet (USDT-M). The application supports BUY and SELL orders, input validation, structured logging, and exception handling using a clean modular architecture.

---

# Features

- Place MARKET orders on Binance Futures Testnet
- Place LIMIT orders on Binance Futures Testnet
- Supports both BUY and SELL order sides
- CLI-based interaction using argparse
- Input validation for order parameters
- Structured logging of API requests, responses, and errors
- Exception handling for invalid inputs and API failures
- Modular and reusable project structure

---

# Project Structure

```bash
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│
├── logs/
│   └── trading.log
│__Venv/ --
├── cli.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

---

# Technologies Used

- Python 3
- python-binance
- python-dotenv
- argparse
- logging

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <your_repository_url>
cd trading_bot
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

---

## 3. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the root directory:

```env
API_KEY=your_binance_testnet_api_key
API_SECRET=your_binance_testnet_api_secret
```

---

# Binance Futures Testnet

Base URL used for all Futures API interactions:

```bash
https://testnet.binancefuture.com
```

---

# Run Examples

## MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Example Output

```bash
===== ORDER REQUEST =====
Symbol        : BTCUSDT
Side          : BUY
Order Type    : MARKET
Quantity      : 0.001

===== ORDER SUCCESS =====
Order ID      : 13120714828
Symbol        : BTCUSDT
Side          : BUY
Order Type    : MARKET
Status        : NEW
Executed Qty  : 0.0000
Average Price : 0.00
```

---

## LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000
```

### Example Output

```bash
===== ORDER REQUEST =====
Symbol        : BTCUSDT
Side          : SELL
Order Type    : LIMIT
Quantity      : 0.001
Price         : 120000.0

===== ORDER SUCCESS =====
Order ID      : 13120715177
Symbol        : BTCUSDT
Side          : SELL
Order Type    : LIMIT
Status        : NEW
Executed Qty  : 0.0000
Average Price : 0.00
```

---

# Validation Examples

## Invalid Side

```bash
python cli.py --symbol BTCUSDT --side ABC --type MARKET --quantity 0.001
```

### Output

```bash
===== ORDER FAILED =====
Side must be BUY or SELL
```

---

## Invalid Quantity

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity -1
```

### Output

```bash
===== ORDER FAILED =====
Quantity must be greater than 0
```

---

# Logging

All API requests, responses, and errors are logged inside:

```bash
logs/trading.log
```

The log file includes:
- Order request details
- API responses
- Error messages
- Timestamped execution logs

---

# Exception Handling

The application handles:
- Invalid order side
- Invalid order type
- Invalid quantity
- Missing LIMIT order price
- API request failures
- Binance API exceptions

---

# Assumptions

- Binance Futures Testnet account is already created
- Valid Futures Testnet API credentials are available
- Internet connection is active
- Python 3.x is installed

---

# Notes

- This project uses Binance Futures Testnet (USDT-M) for safe testing.
- No real funds are used.
- Logs are excluded from GitHub using `.gitignore`.
- Environment variables are used to securely manage API credentials.

---

# Author

Vijay Kumar Singh