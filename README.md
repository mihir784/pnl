# Portfolio & PnL Service

This service manages a cryptocurrency portfolio and calculates Profit & Loss (PnL) for transactions using <b>average based calculations</b>.

---

### Supported Symbols and LTP (Last Traded Price)

The service currently supports the following symbols with their respective last traded prices (LTP):

```python
ltp_map = {
    "BTC": 110000,
    "ETH": 4400,
    "XRP": 3,
    "LTC": 110,
    "SOL": 190,
}
```
---

## Requirements

- Python 3.8+
- Install dependencies using:
  `pip install -r requirements.txt`

---

## Running the Server

```bash
uvicorn main:app --reload
```

---

## API Documentation and Testing

You can access the interactive Swagger UI for API documentation:

```http://localhost:8000/```


Use this UI to explore all available endpoints and execute API calls directly from your browser.

Alternatively, you can use tools like Postman to make HTTP requests to the server.