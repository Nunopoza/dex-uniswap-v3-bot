import time
import pandas as pd
from datetime import datetime

class PriceFeed:
    def __init__(self, pool, csv_path="data/prices.csv"):
        self.pool = pool
        self.csv_path = csv_path

        try:
            pd.read_csv(self.csv_path)
        except FileNotFoundError:
            df = pd.DataFrame(columns=["timestamp", "price", "liquidity"])
            df.to_csv(self.csv_path, index=False)

    def get_price_once(self):
        state = self.pool.get_pool_state()
        return {
            "timestamp": datetime.utcnow().isoformat(),
            "price": state["price"],
            "liquidity": state["liquidity"],
        }


    def save_price(self, price_data):
        df = pd.DataFrame([price_data])
        df.to_csv(self.csv_path, mode="a", header=False, index=False)


    def stream_prices(self, interval_sec=15):

        print(f"Iniciando monitoreo del pool cada {interval_sec}s...")
        while True:
            data = self.get_price_once()
            print(f"[{data['timestamp']}] Precio: {data['price']} | Liquidez: {data['liquidity']}")
            self.save_price(data)
            time.sleep(interval_sec)