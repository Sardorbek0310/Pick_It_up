class Cart:
    def __init__(self):
        self.items={}
        self.place_name=None

    # Adds products only from the same shop or restaurant
    def add(self, product, quantity, place_name):
        if self.is_empty():
            self.place_name=place_name

        elif self.place_name!=place_name:
            return False

        if product.name in self.items:
            self.items[product.name]["quantity"] += quantity
        else:
            self.items[product.name]={"product": product, "quantity": quantity}

        return True

    #Remove the product from the cart if it exists, otherwise return False
    def remove(self, product_name):
        key=product_name.strip().lower()

        for name in list(self.items.keys()):
            if name.lower()==key:
                del self.items[name]

                if self.is_empty():
                    self.place_name=None

                return True

        return False


    #Calculate the total price of all items in the cart by multiplying the price of each product by its quantity and summing them up
    def total(self):
        amount=0
        for item in self.items.values():
            amount+=item["product"].price * item["quantity"]
        return amount
    
    #Check if the cart is empty
    def is_empty(self):
        return len(self.items)==0

    #Display the contents of the cart, including product names, quantities, and total price. If the cart is empty, print a message indicating that.
    def show(self):
        if self.is_empty():
            print("Your cart is empty.")
            return
        print(f"\nYOUR CART - {self.place_name.upper()}:")
        for item in self.items.values():
            product = item["product"]
            quantity = item["quantity"]
            print(f"{product.name} x {quantity} = {product.price * quantity:,.0f} UZS")
        print(f"Total: {self.total():,.0f} UZS")


 
















