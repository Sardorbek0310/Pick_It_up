class Cart:
    def __init__(self):
        self.items={}

    def add(self, product, quantity): #Increase the quantity of the product if it already exists in the cart, otherwise add it as a new item
        if product.name in self.items:
            self.items[product.name]["quantity"] += quantity
        else:
            self.items[product.name]={"product": product, "quantity": quantity}

    def remove(self, product_name): #Remove the product from the cart if it exists, otherwise return False
        key = product_name.strip().lower()
        for name in list(self.items.keys()):
            if name.lower()==key:
                del self.items[name]
                return True
        return False

    def total(self): #Calculate the total price of all items in the cart by multiplying the price of each product by its quantity and summing them up
        amount=0
        for item in self.items.values():
            amount+=item["product"].price * item["quantity"]
        return amount

    def is_empty(self): #Check if the cart is empty
        return len(self.items)==0

    def show(self): #Display the contents of the cart, including product names, quantities, and total price. If the cart is empty, print a message indicating that.
        if self.is_empty():
            print("Your cart is empty.")
            return
        print("\nYOUR CART:")
        for item in self.items.values():
            product = item["product"]
            quantity = item["quantity"]
            print(f"{product.name} x {quantity} = {product.price * quantity:,.0f} UZS")
        print(f"Total: {self.total():,.0f} UZS")


 
















