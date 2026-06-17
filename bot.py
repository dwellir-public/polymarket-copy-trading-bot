# bot.py
import time
from detect import poll_target_trades
from market import market_for_token
from trade import make_client, replicate

TARGET = "0x32ed1015ee881fb4050e4d132b8e4850d85c4391"
YOUR_CAPITAL = 500.0
TARGET_CAPITAL = 50_000.0  # estimate or read from /positions


def run():
    client = make_client()
    seen = set()
    print(f"copying {TARGET}")
    while True:
        for action in poll_target_trades(TARGET, seen):
            market = market_for_token(action["asset"])
            print(
                f"target {action['side']} {action['size']} @ {action['price']} "
                f"on {market['question']}"
            )
            order = replicate(client, market, action, YOUR_CAPITAL, TARGET_CAPITAL)
            print("  replicated:", order.get("orderID", order))
        time.sleep(3)


if __name__ == "__main__":
    run()
