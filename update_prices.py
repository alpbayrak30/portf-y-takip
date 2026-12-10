import json
from datetime import datetime, timezone
import yfinance as yf

SYMBOLS = [
    "ALAB", "AMAT", "AMD", "AMZN", "ANET", "ANT", "AVAV", "AVGO",
    "AXON", "BE", "CBRS", "CLS", "COHR", "CRDO", "DRAM",
    "GEV", "GOOGL", "INTC", "META", "NBIS", "NVDA", "RKLB", "RTX",
    "SPCX", "TSLA", "TSM", "UUUU", "VRT",
    "USDTRY=X"
]

data = {
    "updated_at": datetime.now(timezone.utc).isoformat(),
    "prices": {}
}

for sym in SYMBOLS:
    try:
        ticker = yf.Ticker(sym)
        price = ticker.fast_info["lastPrice"]
        clean_key = sym.replace(".IS", "").replace("=X", "")
        data["prices"][clean_key] = round(float(price), 4)
    except Exception as e:
        print(f"Hata ({sym}): {e}")

with open("prices.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Fiyatlar başarıyla güncellendi.")
