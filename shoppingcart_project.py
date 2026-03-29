class ShoppingCart:
    def __init__ (self, total):
        self.total = total
        
    def add_item(self, price):
        self.total += price 
        
    def remove_item(self, price):
        if price > self.total:
            print("Item cannot be removed")
        else: 
            self.total -= price
        
    def show_total(self):
        print(f"The total cost: {self.total}")
        
shopping_cart = ShoppingCart(0)
shopping_cart.add_item(float(input("Enter the price of the item to add: ")))
shopping_cart.remove_item(float(input("Enter the price of the item to remove: ")))
shopping_cart.show_total()
