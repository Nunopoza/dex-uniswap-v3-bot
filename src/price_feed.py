class PriceFeed:
    def __init__(self, pool):
        self.pool = pool

    def get_price(self):
        return self.pool.get_pool_state()
