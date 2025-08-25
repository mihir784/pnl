from cache import *
from constants import ltp_map
import threading


def getPortfolio():
    results = []
    for coin_data in getUserPortfolio().values():
        symbol = coin_data["symbol"]
        quantity = coin_data["quantity"]
        pnl_data = getUserPnl(symbol)
        avg_buy_price = pnl_data.get("avg_buy_price", 0)
        results.append({
            "symbol": symbol,
            "quantity": quantity,
            "invested_amount": avg_buy_price * quantity,
            "ltp": ltp_map[symbol],
        })
    return {"coins" : results}

def getPnl():
    results = []
    total_realized_pnl, total_unrealized_pnl = 0, 0
    for coin_data in getUserPortfolio().values():
        symbol = coin_data["symbol"]
        pnl_data = getUserPnl(symbol)
        ltp = ltp_map[symbol]
        avg_buy_price = pnl_data.get("avg_buy_price", 0)
        realized_pnl = pnl_data.get("realized_pnl", 0)
        unrealized_pnl = (ltp - avg_buy_price) * coin_data["quantity"]
        results.append({
            "symbol": symbol,
            "ltp": ltp,
            "avg_buy_price": avg_buy_price,
            "realized_pnl": pnl_data.get("realized_pnl", 0),
            "unrealized_pnl": unrealized_pnl,
        })
        total_realized_pnl += realized_pnl
        total_unrealized_pnl += unrealized_pnl

    pnl_data = {
        "total_realized_pnl": total_realized_pnl,
        "total_unrealized_pnl": total_unrealized_pnl,
        "coins": results
    }
    return pnl_data

def processTransaction(symbol, quantity, price, side, timestamp):
    if side == "SELL":
        coin_data = portfolio_cache.get(symbol)
        if coin_data is None or coin_data["quantity"] < quantity:
            return {"message": f"Insufficient balance for selling {symbol}."}
    
    addTransaction({
        "symbol": symbol,
        "quantity": quantity,
        "price": price,
        "side": side,
        "timestamp": timestamp
    })
    threading.Thread(
        target=processTransactionPnL,
        args=(symbol, quantity, price, side),
        daemon=True
    ).start()

    return {"message": f"Transaction for {symbol} is being processed."}


def processTransactionPnL(symbol, quantity, price, side):
    coin_data = portfolio_cache.get(symbol)
    pnl_data = pnl_cache.get(symbol)
    if coin_data is None:
        coin_data = {
            "symbol": symbol,
            "quantity": 0
        }
        portfolio_cache[symbol] = coin_data
    if pnl_data is None:
        pnl_data = {
            "avg_buy_price": 0,
            "realized_pnl": 0
        }
        pnl_cache[symbol] = pnl_data

    if side == "BUY":
        total_cost = (pnl_data["avg_buy_price"] * coin_data["quantity"]) + (price * quantity)
        coin_data["quantity"] += quantity
        pnl_data["avg_buy_price"] = total_cost / coin_data["quantity"]
    else:
        realized_pnl = (price - pnl_data["avg_buy_price"]) * quantity
        pnl_data["realized_pnl"] += realized_pnl
        coin_data["quantity"] -= quantity
        if coin_data["quantity"] == 0:
            pnl_data["avg_buy_price"] = 0

    updatePortfolio(symbol, coin_data)
    updatePnl(symbol, pnl_data)