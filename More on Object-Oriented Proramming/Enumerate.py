class inventory:
    def __init__(self, items):
        self.items = items
    def display_inventory(self):
        print('Current Inventory:')
        for i, product in enumerate(self.items, start=1):
            print(f'{i}. {product}')
groceries = inventory(['apples', 'bananas', 'cherries'])
groceries.display_inventory()