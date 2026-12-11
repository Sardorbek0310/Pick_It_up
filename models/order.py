#Initialize an Order object with order details, including order ID, customer username, place name, items, total price, ready time, preparation time, and order type (ASAP or scheduled)
from models.colors import cyan, yellow, green, red, reset

class Order:
    def __init__(
        self, order_id, customer_username, place_name, items, 
        total, ready_at, preparation_minutes, order_type):

        self.order_id=order_id
        self.customer_username=customer_username
        self.place_name=place_name
        self.items=items

        self.subtotal = total
        self.service_fee = 2000
        self.total = self.subtotal + self.service_fee

        self.status="Active"
        self.ready_at=ready_at
        self.preparation_minutes=preparation_minutes
        self.order_type=order_type

    # Marks an active order as ready for pickup
    def mark_ready(self):
        if self.status=="Active":
            self.status="Ready"
            return True
        return False

    # Completes the order after the customer collects it
    def complete(self):
        if self.status=="Ready":
            self.status="Completed"
            return True
        return False

    # Allows cancellation only while the order is active
    def cancel(self):
        if self.status=="Active":
            self.status="Cancelled"
            return True
        return False
    
    # Return the order status with its corresponding color.
    def colored_status(self):
        if self.status=="Active":
            return f"{cyan}{self.status}{reset}"

        elif self.status=="Ready":
            return f"{yellow}{self.status}{reset}"

        elif self.status=="Completed":
            return f"{green}{self.status}{reset}"

        elif self.status=="Cancelled":
            return f"{red}{self.status}{reset}"

        return self.status

    # Shows the order details, including items, subtotal, service fee, and total price
    def show(self): 
        print(f"\nOrder #{self.order_id}") 
        print(f"{self.place_name} | {self.total:,.0f} UZS | Status: {self.colored_status()}")
        
        for item in self.items:
            print(f"  - {item['name']} x {item['quantity']}")
        
        print(f"  Subtotal: {self.subtotal:,.0f} UZS")
        print(f"  Service fee: {self.service_fee:,.0f} UZS")
        print(f"  Total: {self.total:,.0f} UZS")

        if self.order_type=="ASAP":
            print(f"   Estimated preparation: {self.preparation_minutes} minutes")
        else:
            print("   Scheduled order")
            
        print(f"   Ready at: {self.ready_at.strftime('%I:%M %p')}")


