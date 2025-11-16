class UniswapV3Pool:
    def __init__(self, w3, pool_address):
        self.w3 = w3
        self.pool_address = pool_address

    def get_pool_state(self):
        return {
            'price': None,
            'liquidity': None
        }
