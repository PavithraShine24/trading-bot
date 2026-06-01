# 🚀 Binance Futures Testnet Trading Bot

## 📌 Overview

This project is a Python-based trading bot that interacts with the **Binance Futures Testnet (USDT-M)** to place **BUY and SELL orders**.  

It supports both **Market and Limit orders**, with proper validation, logging, and a command-line interface (CLI).

---

## ⚙️ Features

- 📈 Market Orders
- 📉 Limit Orders
- 🔁 BUY and SELL support
- 💻 Command Line Interface (CLI)
- ✅ Input validation for safe execution
- 🧾 Structured logging system
- ❌ Error handling for API and input failures

---

## 📁 Project Structure

```bash
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   └── validators.py
├── logging_config.py
├── logs/
│   └── trading_log
├── cli.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```
---

## 📦 Installation

### 1️⃣ Clone the repository

git clone https://github.com/PavithraShine24/trading-bot.git
cd trading-bot

### 2️⃣ Install dependencies
pip install -r requirements.txt

 ### 🔐 API Configuration

Create a .env file in the project root directory:

API_KEY=your_api_key

API_SECRET=your_api_secret

### 🚀 Usage

📊 Market Order (BUY)

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

📊 Market Order (SELL)

python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001

📉 Limit Order (BUY)

python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000

📉 Limit Order (SELL)

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000

🧾 Logging

All API requests, responses, and errors are stored in:

logs/trading.log

This helps in debugging and tracking order execution history.

### ⚠️ Assumptions

1. Binance Futures Testnet account is used

2. Valid API credentials are provided via .env

3. Only USDT-M Futures supported

4. Internet connection is required

5. Python 3.x environment

### 👨‍💻 Author

Pavithra Shine
