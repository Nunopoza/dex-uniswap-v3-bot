from web3 import Web3
import json

ERC20_ABI = json.loads("""
[
    {
        "constant": true,
        "inputs": [{"name": "_owner", "type": "address"}],
        "name": "balanceOf",
        "outputs": [{"name": "balance", "type": "uint256"}],
        "type": "function"
    },
    {
        "constant": true,
        "inputs": [],
        "name": "decimals",
        "outputs": [{"name": "", "type": "uint8"}],
        "type": "function"
    },
    {
        "constant": true,
        "inputs": [],
        "name": "symbol",
        "outputs": [{"name": "", "type": "string"}],
        "type": "function"
    }
]
""")

class Wallet:
    def __init__(self, w3: Web3, address: str):
        self.w3 = w3
        self.address = Web3.to_checksum_address(address) if address else None

        if not self.address:
            print(" Wallet sin dirección. Solo se podrá simular trades.")

    def get_eth_balance(self):
        if not self.address:
            return 0
        wei_balance = self.w3.eth.get_balance(self.address)
        return self.w3.from_wei(wei_balance, "ether")
    
    def get_token_balance(self, token_address: str, token_decimals: int):
        if not self.address:
            return 0
        
        token = self.w3.eth.contract(address=Web3.to_checksum_address(token_address), abi=ERC20_ABI)
        raw_balance = token.functions.balanceOf(self.address).call()

        return raw_balance / (10 ** token_decimals)


    def get_token_symbol(self, token_address: str):
        token = self.w3.eth.contract(address=Web3.to_checksum_address(token_address), abi=ERC20_ABI)
        return token.functions.symbol().call()    
    
    def summary(self, token0_address=None, token0_decimals=None, token1_address=None, token1_decimals=None):
        print(" RESUMEN WALLET")
        print(f"Dirección: {self.address}")

        print(f"ETH: {self.get_eth_balance()}")

        if token0_address:
            bal0 = self.get_token_balance(token0_address, token0_decimals)
            print(f"Token0 balance: {bal0}")

        if token1_address:
            bal1 = self.get_token_balance(token1_address, token1_decimals)
            print(f"Token1 balance: {bal1}")
        print("-------------------------------")