import os, ccxt, pandas as pd

ex = ccxt.binance({
    "apiKey": os.environ["API_KEY"],
    "secret": os.environ["API_SECRET"],
    "enableRateLimit": True,
})
ex.set_sandbox_mode(True)  # Testnet only

def rsi(closes, n=14):
    d = pd.Series(closes).diff()
    g = d.clip(lower=0).rolling(n).mean()
    l = (-d.clip(upper=0)).rolling(n).mean()
    return 100 - (100 / (1 + g / l.replace(0, 1e-9)))

ohlcv = ex.fetch_ohlcv("BTC/USDT", "1h", limit=50)
val = rsi([r[4] for r in ohlcv]).iloc[-1]
print("RSI:", round(val, 2))
if val < 30:
    ex.create_market_buy_order("BTC/USDT", 0.001)
    print("BUY")
