def replicate(client, market, target_action, your_capital, target_capital):
    token_id = target_action["asset"]
    side = BUY if target_action["side"] == "BUY" else SELL
    # proportional sizing: match the target's allocation, scaled to your bankroll
    size = round(target_action["size"] * (your_capital / target_capital), 2)
    price = best_ask(token_id) if side == BUY else best_bid(token_id)

    order = client.create_and_post_order(
        OrderArgs(token_id=token_id, price=price, size=size, side=side),
        PartialCreateOrderOptions(neg_risk=market.get("negRisk", False)),
        OrderType.FAK,  # fill what's available now, cancel the rest
    )
    return order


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
            print(f"target {action['side']} {action['size']} @ {action['price']} "
                  f"on {market['question']}")
            order = replicate(client, market, action, YOUR_CAPITAL, TARGET_CAPITAL)
            print("  replicated:", order.get("orderID", order))
        time.sleep(3)

if __name__ == "__main__":
    run()
