from web3 import Web3
import os


def init_web3():
    rpc = os.getenv('RPC_URL')
    w3 = Web3(Web3.HTTPProvider(rpc))
    if not w3.is_connected():
        raise Exception('Error conectando con RPC')
    return w3
