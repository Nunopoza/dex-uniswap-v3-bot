class StrategyBasic:
    def __init__(self, cfg):
        self.cfg = cfg
        self.position_open = False
        self.entry_price = None

    def on_new_price(self, price):
        return 'HOLD'
