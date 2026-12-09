class Order:
    def __init__(
        self, order_id, customer_username, place_name, items, 
        total, ready_at, preparation_minutes, order_type):
            #Initialize an Order object with order details, including order ID, customer username, place name, items, total price, ready time, preparation time, and order type (ASAP or scheduled)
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

    def show(self): #Display the order details, including items, subtotal, service fee, and total price

        print(f"Order #{self.order_id}") 
        print(f"{self.place_name} | {self.total:,.0f} UZS | Status: {self.status}")
        
        for item in self.items:
            print(f"  - {item['name']} x {item['quantity']}")
        
        print(f"  Subtotal: {self.subtotal:,.0f} UZS")
        print(f"  Service fee: {self.service_fee:,.0f} UZS")
        print(f"  Total: {self.total:,.0f} UZS")

        if self.order_type=="ASAP":
            print(f"  Estimated preparation: {self.preparation_minutes} minutes")
        else:
            print("  Scheduled order")
            
        print(f"  Ready at: {self.ready_at.strftime('%I:%M %p')}")


