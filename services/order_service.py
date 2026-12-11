from datetime import datetime, timedelta 
from models.order import Order

class OrderService:
    # this func calculate estimated preparation time for all cart items
    def estimate_preparation(self, cart):
         # if it is empty there is no need to preperetion time
        if cart.is_empty():
            return 0
        
        longest_time = 0
<<<<<<< HEAD
        # loop here to find the longest preperation time
        for item in cart.items.values():
            product = item["product"]
            longest_time = max(longest_time, product.preparation_minutes)
        # adding 2 extra min for additional cart item
        extra_items = max(0, len(cart.items) - 1)
        # returning total estimatrd preperation time
        return longest_time + (extra_items * 2)
=======
        total_quantity=0
        for item in cart.items.values():
            product=item["product"]
            longest_time=max(longest_time, product.preparation_minutes)
            total_quantity+=item["quantity"]

        extra_items=max(0, total_quantity-1)
        return longest_time+(extra_items*2)
>>>>>>> 8c9c54c2d6a4efac7ccbcda61dd86dd811e6808d

    def checkout(self, customer, place_name, order_id, promo=None, scheduled_time=None):
    #creating a new order for the customer
        # need to check if it is empty
        if customer.cart.is_empty(): 
            return None
        
        if customer.cart.place_name!=place_name:
            return None
    
        items = []
<<<<<<< HEAD
        # loop to collect product information from the shopping cart
=======
        
>>>>>>> 8c9c54c2d6a4efac7ccbcda61dd86dd811e6808d
        for item in customer.cart.items.values():
            product = item["product"] 
            # storing here product name, quantity, and price
            items.append({"name": product.name, 
                "quantity": item["quantity"],
                "unit_price": product.price,})
         # calculating the total price of all products
        total = customer.cart.total()
        # if they use promocode we need to apply it
        if promo: 
            total = promo.apply(total) 

        preparation_minutes = self.estimate_preparation(customer.cart) # calculating estimated prep time
        now = datetime.now() # getting here current date and time

        # Checking here whether the order is scheduled or ASAP
        if scheduled_time is None:
            # calculating ready time based on preparation time
            ready_at = now + timedelta(minutes=preparation_minutes) 
            order_type = "ASAP" 
        else: 
#if it is not use the customer's selected scheduled time
            ready_at = scheduled_time
            order_type = "SCHEDULED"
        # creating an Order object with all order information
        order = Order(order_id,
            customer.username,
            place_name,
            items,
            total,
            ready_at,
            preparation_minutes,
            order_type,)
        # need to add order to the history
        customer.orders.append(order)
         # clearing shopping cart after successful checkout
        customer.cart = customer.cart.__class__()
        return order
<<<<<<< HEAD
    # canceletion an active order using its ID
    def cancel(self, customer, order_id):
        # search through all orders belonging to the customer
        for order in customer.orders:
             #checking if order ID matches and the order is active
            if order.order_id == order_id and order.status == "Active":
                # need to chenge it to Canceled status
                order.status = "Cancelled"
                return True
=======

# Find the customer's order and request its cancellation.
    def cancel_order(self, customer, order_id):
        for order in customer.orders:
            if order.order_id==order_id:
                return order.cancel()
>>>>>>> 8c9c54c2d6a4efac7ccbcda61dd86dd811e6808d
        return False
    #returning false if there is no active mathcing order was found
    





    