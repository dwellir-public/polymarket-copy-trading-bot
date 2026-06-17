# trade.py
import os
from py_clob_client_v2.client import ClobClient
from py_clob_client_v2.clob_types import OrderArgs, OrderType, PartialCreateOrderOptions
from py_clob_client_v2.order_builder.constants import BUY, SELL
from reads import best_ask, best_bid

HOST = "https://clob.polymarket.com"


def make_client() -> ClobClient:
    client = ClobClient(HOST, key=os.environ["PRIVATE_KEY"], chain_id=137)
    client.set_api_creds(client.create_or_derive_api_creds())
    return client


def replicate(client, market, target_action, your_capital, target_capital):
    token_id = target_action["asset"]
    side = BUY if target_action["side"] == "BUY" else SELL
    size = round(target_action["size"] * (your_capital / target_capital), 2)
    price = best_ask(token_id) if side == BUY else best_bid(token_id)

    order = client.create_and_post_order(
        OrderArgs(token_id=token_id, price=price, size=size, side=side),
        PartialCreateOrderOptions(neg_risk=market.get("negRisk", False)),
        OrderType.FAK,
    )
    return order
