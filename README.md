# Binance Futures Testnet Trading Bot

A simple, structured command-line trading bot for Binance Futures Testnet (USDT-M), completely written in Python. It supports placing MARKET and LIMIT orders with interactive CLI inputs.

## Setup Instructions

1. **Clone the repository or download the source code**
2. **Setup virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Or `venv\Scripts\activate` on Windows
   ```
3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Environment Variables**
   Create a `.env` file in the root directory (copy `.env.example`).
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and add your testnet keys:
   ```env
   BINANCE_TESTNET_API_KEY=your_testnet_api_key_here
   BINANCE_TESTNET_SECRET_KEY=your_testnet_secret_key_here
   ```

## How to Run Examples

### 1. Interactive Order Placement
You can start the tool in interactive mode where it prompts you for inputs:
```bash
python cli.py place-order
```
Follow the interactive prompts to place your order.

### 2. Fast/Automated Order Placement (CLI Arguments)
You can directly pass the required arguments:

**Place a MARKET BUY Order**
```bash
python cli.py place-order --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

**Place a LIMIT SELL Order**
```bash
python cli.py place-order --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 90000
```

### 3. Check Connection
Verify your keys and connection:
```bash
python cli.py exchange-info
```

## Logs & Error Handling
- All API interactions, orders, and errors are securely logged into `bot.log` located in the root directory.
- Interactive alerts will cleanly display in the terminal and tell you about invalid symbols, invalid API keys, etc.

## Assumptions
- Only USDT-M futures on the Binance Testnet are required as per requirements.
- The user will provide a valid `.env` file matching their testnet credentials.
