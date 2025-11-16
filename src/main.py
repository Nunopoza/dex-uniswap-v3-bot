import argparse
from time import sleep
from datetime import datetime
from config_loader import load_config
from web3_client import init_web3
from uniswap_v3_pool import UniswapV3Pool
from price_feed import PriceFeed
from strategy_basic import StrategyBasic
from trade_executor import TradeExecutor
from wallet import Wallet

def run_monitor(price_feed, interval):
    print("Iniciando monitor de precios...")
    while True:
        data = price_feed.get_price_once()
        print(f"[{data['timestamp']}] Precio: {data['price']} | Liquidez: {data['liquidity']}")
        sleep(interval)

def run_simulation(price_feed, strategy, executor, interval):
    print("Iniciando simulación de estrategia...")
    while True:
        data = price_feed.get_price_once()
        action_data = strategy.on_new_price(data)
        if action_data["action"] != "HOLD":
            executor.execute(action_data)
        sleep(interval)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", type=str, choices=["monitor", "simulate"], default="monitor")
    args = parser.parse_args()

    cfg = load_config()
    print("Configuración cargada correctamente.")

    # Inicializar Web3
    w3 = init_web3()

    # Wallet
    wallet = Wallet(w3, address=None)

    # Pool
    pool_cfg = cfg["uniswap_v3"]
    token_cfg = cfg["tokens"]

    pool = UniswapV3Pool(
    w3=w3,
    pool_address=pool_cfg["pool_address"],
    token0_decimals=token_cfg["token0_decimals"],
    token1_decimals=token_cfg["token1_decimals"],
    )

    # PriceFeed
    price_feed = PriceFeed(pool)

    # Strategy
    strategy = StrategyBasic(cfg)

    # Executor
    executor = TradeExecutor(w3)

    interval = cfg["price_feed"]["poll_interval_sec"]

    print(f"Bot iniciado en modo: {args.mode}")


    if args.mode == "monitor":
        run_monitor(price_feed, interval)
    elif args.mode == "simulate":
        run_simulation(price_feed, strategy, executor, interval)

if __name__ == "__main__":
    main()
