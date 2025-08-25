transactions = []
portfolio_cache = {}
pnl_cache = {}

def getUserPortfolio():
    return portfolio_cache

def getUserPnl(symbol):
    return pnl_cache[symbol]

def updatePortfolio(symbol, coinData):
    portfolio_cache[symbol] = coinData

def updatePnl(symbol, pnlData):
    pnl_cache[symbol] = pnlData

def addTransaction(transaction):
    transactions.append(transaction)
