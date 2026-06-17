# market.py
import requests

GAMMA_API = "https://gamma-api.polymarket.com"

def market_for_token(token_id: str) -> dict:
    """Resolve an outcome token id to its market via Gamma."""
    resp = requests.get(
        f"{GAMMA_API}/markets",
        params={"clob_token_ids": token_id},
        timeout=10,
    )
    resp.raise_for_status()
    markets = resp.json()
    if not markets:
        raise ValueError(f"no market for token {token_id}")
    return markets[0]
