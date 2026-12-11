# Blueprint representing a menu item or product
class Product:
    # Initialize a new Product instance (preparation_minutes defaults to 10)
    def __init__(self, name, price, preparation_minutes=10):
        self.name=name
        self.price=price
        self.preparation_minutes=preparation_minutes

# Display formatted product details in the console
    def show(self):
        print(f"- {self.name}")
        # Format with thousand separators and no decimals
        print(f"  Price: {self.price:,.0f} UZS")
        print(f"  Preparation: {self.preparation_minutes} min")
        print()
    # Blank line for spacing


