from datetime import datetime, timedelta

class StrategyBasic:
    def __init__(self, cfg):
        self.cfg = cfg["strategy"]

        self.position_open = False
        self.entry_price = None
        self.last_trade_time = None

        self.recent_max_price = None

    def _can_trade_now(self):
        if self.last_trade_time is None:
            return True
        delta = datetime.utcnow() - self.last_trade_time
        return delta.total_seconds() >= self.cfg["min_time_between_trades_sec"]
            
    def update_recent_max(self, price):
        if self.recent_max_price is None or price > self.recent_max_price:
            self.recent_max_price = price       
    
    def on_new_price(self, price_info):
        """
        price_info = {
        "timestamp": "2025-01-01...",
        "price": float,
        "liquidity": int
        }
        """
        price = price_info["price"]
        timestamp = datetime.utcnow()

        self.update_recent_max(price)

        if not self._can_trade_now():
            return {"action": "HOLD"}


        #BUY THE DIP
        if not self.position_open:
            dip_pct = (self.recent_max_price - price) / self.recent_max_price * 100
            if dip_pct >= self.cfg["dip_threshold_pct"]:
                self.position_open = True
                self.entry_price = price
                self.last_trade_time = timestamp
                return {
                    "action": "BUY",
                    "price": price,
                    "reason": f"DIP detected: -{dip_pct:.2f}%",
                    "amount_usd": self.cfg["position_size_usd"]
                }
            return {"action": "HOLD"}


        # SELL THE PUMP
        if self.position_open:
            pump_pct = (price - self.entry_price) / self.entry_price * 100
            if pump_pct >= self.cfg["pump_threshold_pct"]:
                self.position_open = False
                self.last_trade_time = timestamp
                result = {
                    "action": "SELL",
                    "price": price,
                    "reason": f"PUMP detected: +{pump_pct:.2f}%"
                }
                self.entry_price = None
                self.recent_max_price = None
                return result
            
        return {"action": "HOLD"}
