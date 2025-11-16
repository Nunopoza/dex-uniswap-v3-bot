import os

# Archivos con su contenido inicial
files = {
    "README.md": "# DEX Uniswap v3 Bot\n\nBot de trading y monitoreo para Uniswap V3 en Ethereum Mainnet.",
    "requirements.txt": "web3\npython-dotenv\npandas\nrich\n",
    ".env.example": 'RPC_URL="https://mainnet.infura.io/v3/TU_API_KEY"\nPRIVATE_KEY=""\nWALLET_ADDRESS=""\nTRADING_ENABLED=false\n',
    "config/config.example.json": """{
  "network": "mainnet",
  "tokens": {
    "token0_symbol": "USDC",
    "token0_address": "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48",
    "token0_decimals": 6,
    "token1_symbol": "WETH",
    "token1_address": "0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2",
    "token1_decimals": 18
  },
  "uniswap_v3": {
    "pool_address": "0x88e6A0c2dDD26FEEb64F039a2c41296FcB3f5640",
    "fee_tier": 3000
  },
  "strategy": {
    "dip_threshold_pct": 2.0,
    "pump_threshold_pct": 3.0,
    "position_size_usd": 50.0,
    "min_time_between_trades_sec": 300
  },
  "price_feed": {
    "poll_interval_sec": 15
  }
}""",
    "src/main.py": "from config_loader import load_config\n\n\ndef main():\n    cfg = load_config()\n    print(\"Bot iniciado en modo base. Config cargada.\")\n\n\nif __name__ == '__main__':\n    main()\n",
    "src/config_loader.py": "import json\nfrom dotenv import load_dotenv\nimport os\n\n\ndef load_config():\n    load_dotenv()\n    with open('config/config.example.json') as f:\n        return json.load(f)\n",
    "src/web3_client.py": "from web3 import Web3\nimport os\n\n\ndef init_web3():\n    rpc = os.getenv('RPC_URL')\n    w3 = Web3(Web3.HTTPProvider(rpc))\n    if not w3.is_connected():\n        raise Exception('Error conectando con RPC')\n    return w3\n",
    "src/uniswap_v3_pool.py": "class UniswapV3Pool:\n    def __init__(self, w3, pool_address):\n        self.w3 = w3\n        self.pool_address = pool_address\n\n    def get_pool_state(self):\n        return {\n            'price': None,\n            'liquidity': None\n        }\n",
    "src/price_feed.py": "class PriceFeed:\n    def __init__(self, pool):\n        self.pool = pool\n\n    def get_price(self):\n        return self.pool.get_pool_state()\n",
    "src/strategy_basic.py": "class StrategyBasic:\n    def __init__(self, cfg):\n        self.cfg = cfg\n        self.position_open = False\n        self.entry_price = None\n\n    def on_new_price(self, price):\n        return 'HOLD'\n",
    "src/trade_executor.py": "class TradeExecutor:\n    def __init__(self, w3):\n        self.w3 = w3\n\n    def execute(self, action, amount):\n        print(f'Simulando acción: {action}, monto: {amount}')\n",
    "src/wallet.py": "class Wallet:\n    def __init__(self, w3, address):\n        self.w3 = w3\n        self.address = address\n\n    def get_eth_balance(self):\n        return None\n",
    "src/logger_setup.py": "import logging\n\n\ndef setup_logger():\n    logging.basicConfig(level=logging.INFO)\n    return logging.getLogger('DEXBot')\n"
}

directories = [
    "config",
    "src",
    "data",
    "data/logs"
]

print("Creando estructura del proyecto...")

for d in directories:
    os.makedirs(d, exist_ok=True)
    print(f"✔ Carpeta creada: {d}")

for path, content in files.items():
    with open(path, "w") as f:
        f.write(content)
    print(f"✔ Archivo creado: {path}")

print("\n🎉 Proyecto inicial generado con éxito.")
