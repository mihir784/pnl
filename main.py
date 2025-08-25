from fastapi import FastAPI, HTTPException
from portfolio_pnl import * 
from pydantic import BaseModel, Field

app = FastAPI(title="Portfolio & PnL Service", docs_url="/")

class TransactionRequest(BaseModel):
    symbol: str = Field(..., example="BTC")
    quantity: float = Field(..., example=0.001)
    price: float = Field(..., example=105000)
    side: str = Field(..., example="BUY")
    timestamp: int = Field(..., example=1753603200) 


@app.get("/supported_symbols")
def get_supported_symbols():
    return list(ltp_map.keys());

@app.get("/portfolio")
def get_portfolio():
    return getPortfolio();

@app.get("/pnl")
def get_pnl():
    return getPnl();

@app.post("/transaction")
def transaction(request: TransactionRequest):
    symbol = request.symbol
    symbol = symbol.upper()
    if symbol not in ltp_map:
        raise HTTPException(status_code=400, detail="Invalid symbol")

    price = request.price
    if price <= 0:
        raise HTTPException(status_code=400, detail="Price must be greater than 0")
    
    quantity = request.quantity
    if quantity <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be greater than 0")
    
    side = request.side.upper()
    if side not in ["BUY", "SELL"]:
        raise HTTPException(status_code=400, detail="Side must be either BUY or SELL")

    return processTransaction(symbol, quantity, price, side, request.timestamp)
