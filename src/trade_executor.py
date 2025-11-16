class TradeExecutor:
    def __init__(self, w3):
        self.w3 = w3

    def execute(self, action, amount):
        print(f'Simulando acción: {action}, monto: {amount}')
