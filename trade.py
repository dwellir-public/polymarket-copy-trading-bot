# trade.py
import os
from py_clob_client.client import ClobClient
from py_clob_client.clob_types import OrderArgs, OrderType, PartialCreateOrderOptions
from py_clob_client.order_builder.constants import BUY, SELL
from reads import best_ask, best_bid

HOST = "https://clob.polymarket.com"

def make_client() -> ClobClient:
    client = ClobClient(HOST, key=os.environ["PRIVATE_KEY"], chain_id=137)
    client.set_api_creds(client.create_or_derive_api_creds())
    return client
