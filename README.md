# Polymarket Copy-Trading Bot

Example code for the [How to Build a Polymarket Copy-Trading Bot](https://www.dwellir.com/guides/how-to-build-a-polymarket-trading-bot) guide on Dwellir.

Detects a target wallet's trades on Polymarket, maps them to markets, and replicates orders through the CLOB API on Polygon.

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
DWELLIR_POLYGON_URL="https://api-polygon-mainnet-full.n.dwellir.com/YOUR_KEY" \
PRIVATE_KEY="0x..." WALLET_ADDRESS="0x..." python bot.py
```

Set `TARGET` in `bot.py` to the wallet you want to copy-trade, and `YOUR_CAPITAL` to your position size.
