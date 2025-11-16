import os
from datetime import datetime       
from dotenv import load_dotenv

class TradeExecutor:
    def __init__(self, w3):
        load_dotenv()
        self.w3 = w3
        self.trading_enabled = os.getenv("TRADING_ENABLED", "false").lower() == "true"
        self.wallet_address = os.getenv("WALLET_ADDRESS")
        if not self.wallet_address:
            print(" WALLET_ADDRESS no definido. Solo se podrá simular.")

    def simulate_trade(self, action_data):
        timestamp = datetime.utcnow().isoformat()
        action = action_data.get("action")
        price = action_data.get("price")
        reason = action_data.get("reason", "")
        usd_amount = action_data.get("amount_usd", 0)

        print(f"[SIMULACIÓN - {timestamp}]")
        print(f" Acción: {action}")
        print(f" Precio: {price}")
        print(f" Monto USD: {usd_amount}")
        print(f" Motivo: {reason}")
        print(f" → No se ejecuta transacción real (TRADING_ENABLED=false)")
    
    def execute(self, action, amount):
        action = action_data.get("action")
        if action == "HOLD":
            return
        if not self.trading_enabled:
            return self.simulate_trade(action_data)
        
        # FUTURE
        print("TRADING_ENABLED=true pero ejecución real aún no implementada.")
        self.simulate_trade(action_data)