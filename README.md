# Binance Futures Testnet Trading Bot

A Python command-line bot that places **Market** and **Limit** orders on the Binance Futures **Testnet**, with input validation, logging, and error handling. It only talks to the testnet, so no real funds are used.

## Features

- Market orders and Limit orders (Good-Till-Cancelled)
- BUY and SELL sides
- Command-line interface with an order summary before sending
- Input validation (side, order type, quantity > 0, price required for Limit orders)
- Logging of every order and API response to a log file
- Error handling so a failed order shows a clear message instead of a crash
- API keys loaded from a `.env` file (never hard-coded)

## Tech Stack

Python 3, `python-binance`, `python-dotenv`

## Project Structure

`main.py` imports from a `bot` package, so keep the modules inside a `bot/` folder next to `main.py`:

```text
main.py                 Entry point: parses arguments, validates, places the order
bot/
  __init__.py
  cli.py                Command-line arguments
  client.py             Binance Futures Testnet client (reads keys from .env)
  orders.py             Market and Limit order functions
  validators.py         Input validation
  logging_config.py     Logging setup (writes to logs/trading_bot.log)
requirements.txt
.env                    Your API keys (not committed)
```

## Setup

1. Clone the repository and install the dependencies:

   ```bash
   git clone https://github.com/riteshy1526/Trading-Bot.git
   cd Trading-Bot
   pip install -r requirements.txt
   ```

2. Create testnet API keys at https://testnet.binancefuture.com.

3. Create a `.env` file in the project root:

   ```text
   API_KEY=your_testnet_api_key
   API_SECRET=your_testnet_api_secret
   ```

## Usage

Market order:

```bash
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

Limit order (a price is required):

```bash
python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
```

| Argument | Description |
|---|---|
| `--symbol` | Trading pair, for example `BTCUSDT` |
| `--side` | `BUY` or `SELL` |
| `--type` | `MARKET` or `LIMIT` |
| `--quantity` | Order quantity (must be greater than 0) |
| `--price` | Limit price (required for `LIMIT` orders) |

On success the bot prints the order ID, status, executed quantity, and average price. Every request and response is also written to `logs/trading_bot.log`.

## Disclaimer

This project is for learning and testing on the Binance Futures Testnet only. It is not financial advice.

## Author

Ritesh Kumar Yadav: [GitHub](https://github.com/riteshy1526) | [riteshy1526@gmail.com](mailto:riteshy1526@gmail.com)
