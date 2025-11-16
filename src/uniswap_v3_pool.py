import json
from math import sqrt
from web3 import Web3

POOL_ABI = json.loads("""
[
    {
        "inputs": [],
        "name": "slot0",
        "outputs": [
            {"internalType": "uint160", "name": "sqrtPriceX96", "type": "uint160"},
            {"internalType": "int24", "name": "tick", "type": "int24"},
            {"internalType": "uint16", "name": "observationIndex", "type": "uint16"},
            {"internalType": "uint16", "name": "observationCardinality", "type": "uint16"},
            {"internalType": "uint16", "name": "observationCardinalityNext", "type": "uint16"},
            {"internalType": "uint8", "name": "feeProtocol", "type": "uint8"},
            {"internalType": "bool", "name": "unlocked", "type": "bool"}
        ],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "liquidity",
        "outputs": [{"internalType": "uint128", "name": "", "type": "uint128"}],
        "stateMutability": "view",
        "type": "function"
    }
]
""")

class UniswapV3Pool:
    def __init__(self, w3: Web3, pool_address: str, token0_decimals: int, token1_decimals: int):
        self.w3 = w3
        self.pool = self.w3.eth.contract(address=Web3.to_checksum_address(pool_address), abi=POOL_ABI)
        self.token0_decimals = token0_decimals
        self.token1_decimals = token1_decimals

    def get_raw_slot0(self):
        return self.pool.functions.slot0().call()

    def get_price_token0_per_token1(self):
        slot0 = self.get_raw_slot0()
        sqrtPriceX96 = slot0[0]
        price = (sqrtPriceX96**2) / (2**192)

        # Ajuste por decimales
        price_adjusted = price * 10**(self.token0_decimals - self.token1_decimals)

        # Invertir para obtener USDC por WETH
        final_price = 1 / price_adjusted

        return final_price
    
    def get_liquidity(self):
        return self.pool.functions.liquidity().call()
    
    def get_pool_state(self):
        return {
            'price': self.get_price_token0_per_token1(),
            'liquidity': self.get_liquidity()
        }
