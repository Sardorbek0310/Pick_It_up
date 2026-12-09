from models.product import Product

#Initialize a Meal object with name, price, category, and preparation time (default is 15 minutes)
class Meal(Product): 
    def __init__(self, name, price, category, preparation_minutes=15):
        super().__init__(name, price, preparation_minutes)
        self.category = category
        
    #Display the meal's name, category, price, and preparation time in a formatted string
    def show(self):
        print(f"{self.name} ({self.category}) - {self.price:,.0f} UZS "
            f"(preparation: {self.preparation_minutes} min)")



  