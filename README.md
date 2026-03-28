# Trading Bot for Binance Futures Testnet

A Python application to place MARKET and LIMIT orders on Binance Futures Testnet (USDT-M) via CLI.

## Features

- Place BUY/SELL MARKET and LIMIT orders
- CLI interface with input validation
- Structured logging to file
- Error handling for API and network issues
- Clean, reusable code structure

## Setup

1. **Clone or download the repository**

2. **Install dependencies:**
   ```
   pip install -r requirements.txt
   ```

3. **Set up Binance Futures Testnet:**
   - Register at https://testnet.binancefuture.com
   - Generate API Key and Secret
   - Create `.env` file in the project root:
     ```
     API_KEY=your_api_key
     API_SECRET=your_api_secret
     ```

4. **Activate virtual environment (optional but recommended):**
   ```
   python -m venv venv
   venv\Scripts\activate  # Windows
   pip install -r requirements.txt
   ```

## How to Run

Use the CLI to place orders:

### MARKET Order
```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order
```
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

### Examples

- Buy 0.001 BTC at market price:
  ```
  python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
  ```

- Sell 0.001 BTC at limit price 60000:
  ```
  python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000
  ```

## Assumptions

- Python 3.8+ installed
- Valid Binance Futures Testnet API credentials
- Internet connection for API calls
- Testnet account has sufficient balance (use small quantities)

## Project Structure

```
trading_bot/
  bot/
    __init__.py
    client.py        # Binance API client
    orders.py        # Order placement logic
    validators.py    # Input validation
    logging_config.py # Logging setup
  cli.py             # CLI entry point
  README.md
  requirements.txt
  .env               # API keys (not committed)
  trading.log        # Log file
```

## Logging

All API requests, responses, and errors are logged to `trading.log`.

Sample logs are included in the repository.

## Requirements

- python-binance
- python-dotenv
