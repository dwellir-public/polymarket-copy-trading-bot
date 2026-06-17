# reads.py
import os
import requests
from web3 import Web3

CLOB_API = "https://clob.polymarket.com"
w3 = Web3(Web3.HTTPProvider(os.environ.get("DWELLIR_POLYGON_URL", "")))

PUSD = Web3.to_checksum_address("0xC011a7E12a19f7B1f670d46F03B03f3342E82DFB")
ERC20_BALANCE = "0x70a08231"  # balanceOf(address)


def best_ask(token_id: str) -> float:
    """Lowest ask on the live order book for a token."""
    book = requests.get(
        f"{CLOB_API}/book", params={"token_id": token_id}, timeout=10
    ).json()
    return float(book["asks"][-1]["price"]) if book.get("asks") else None


def best_bid(token_id: str) -> float:
    """Highest bid on the live order book for a token."""
    book = requests.get(
        f"{CLOB_API}/book", params={"token_id": token_id}, timeout=10
    ).json()
    return float(book["bids"][-1]["price"]) if book.get("bids") else None


def pusd_balance(address: str) -> float:
    """pUSD balance (6 decimals) read via Polygon eth_call."""
    addr = Web3.to_checksum_address(address)
    data = ERC20_BALANCE + addr[2:].rjust(64, "0")
    raw = w3.eth.call({"to": PUSD, "data": data})
    return int(raw.hex(), 16) / 1_000_000
