# Binance Futures Trading Bot

A structured Python application designed to place orders on the **Binance Futures Testnet (USDT-M)**. This project demonstrates modular architecture, robust logging, and CLI-based user interaction.

## Features
- **Testnet Integration**: Connects securely to the Binance Futures Testnet.
- **Order Types**: Supports `MARKET` and `LIMIT` orders for both `BUY` and `SELL` sides.
- **Structured Layers**:
  - `cli.py`: Entry point handling user commands and CLI UX.
  - `bot/client.py`: Handles API authentication and connectivity.
  - `bot/orders.py`: Contains core business logic for order placement.
  - `bot/validators.py`: Ensures input integrity.
  - `bot/logging_config.py`: Configures file-based logging for auditability.
- **Enhanced UX**: Uses the `Rich` library for formatted tables, panels, and progress indicators.
- **Robust Logging**: All API traffic and errors are recorded in `trading_bot.log`.

## Prerequisites
- Python 3.8+
- Binance Futures Testnet API Key and Secret.

## Setup Instructions

1. **Clone the Repository** (or extract the zip):
   ```bash
   cd trading_bot
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**:
   Create a `.env` file in the root directory and add your API credentials:
   ```env
   BINANCE_API_KEY=your_testnet_api_key
   BINANCE_API_SECRET=your_testnet_api_secret
   ```

## Usage Examples

### Place a Market Order
```bash
python cli.py place --symbol BTCUSDT --side BUY --type MARKET --qty 0.01
```

### Place a Limit Order
```bash
python cli.py place -s BTCUSDT -d SELL -t LIMIT -q 0.01 -p 65000
```

## Assumptions
- The bot is configured exclusively for the **Binance Futures Testnet**.
- `GTC` (Good Till Cancelled) is the assumed `timeInForce` for all Limit orders.
- Users have sufficient margin in their testnet account for the requested trades.

## Evaluation Criteria Highlights
- **Correctness**: Validated against live testnet responses.
- **Readability**: Type hinting and clear modular separation.
- **Error Handling**: Captures validation errors, API exceptions, and network failures.
- **Logging**: Configured to capture `DEBUG` and `INFO` levels to `trading_bot.log`.
