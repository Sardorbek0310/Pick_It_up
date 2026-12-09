# Blueprint representing a promotional discount code
class PromoCode:
    # Initialize a new PromoCode instance with a code string, percentage discount, and description
    def __init__(self, code, discount, description):
        self.code=code
        self.discount=discount
        self.description=description

# Calculate and return the final price after subtracting the percentage discount from the total
    def apply(self, total):
        return total - (total*self.discount/100)

 