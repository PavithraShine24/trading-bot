Binance Futures Testnet Trading Bot
Overview

This project is a Python-based trading bot that places BUY and SELL orders on Binance Futures Testnet (USDT-M).

Features
Market Orders
Limit Orders
BUY and SELL support
Command Line Interface (CLI)
Input Validation
Logging
Error Handling
Project Structure
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   └── trading.log
│
├── cli.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
Installation

Install the required dependencies:

pip install -r requirements.txt
API Configuration

Create a .env file in the project root directory:

API_KEY=your_api_key
API_SECRET=your_api_secret
Usage
Market Buy Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
Market Sell Order
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
Limit Buy Order
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
Logging

All API requests, responses, and errors are logged to:

logs/trading.log
Assumptions
Binance Demo/Testnet account is configured.
Valid API credentials are provided through the .env file.
Internet connectivity is available.
The application is executed using Python 3.x.

Author
Pavithra Shine