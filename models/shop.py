# Blueprint representing a store or shop that holds a catalog of products
class Shop:
#Initialize a Shop with a name and an optional list of products (defaults to an empty list) 
    def __init__(self, name, products=None):
        self.name=name
        self.products=products if products is not None else []

# Print all available products in the shop, or a message if the catalog is empty
    def show_products(self):
        print("\n======== Products ========:")
        if not self.products:
            print("No products available.")
        for product in self.products:
            product.show()
            print("----------------------------")

# Search for a product by name (case-insensitive) and return it, or return None if not found
    def find_product(self, product_name):
        for product in self.products:
            if product.name.lower()==product_name.lower():
                return product
        return None
    
    