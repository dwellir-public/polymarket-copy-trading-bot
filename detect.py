# detect.py
import time
import requests

DATA_API = "https://data-api.polymarket.com"

def poll_target_trades(target: str, seen: set, limit: int = 20):
    """Yield new TRADE actions for a target wallet, newest first."""
    resp = requests.get(
        f"{DATA_API}/activity",
        params={"user": target, "limit": limit},
        timeout=10,
    )
    resp.raise_for_status()
    for action in resp.json():
        if action.get("type") != "TRADE":
            continue
        tx = action["transactionHash"]
        if tx in seen:
            continue
        seen.add(tx)
        yield action
