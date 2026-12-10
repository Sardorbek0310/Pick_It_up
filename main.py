# Project: Pick It Up

# What it does: Helps customers to preorder products
# Users: Customer of any kind of shop or restaurant
# Input: Mostly menu number and order details
# Output: Menu, text like "Order has been placed", "Cancelled", "Added", "Removed", "Invalid input"

# Classes: Cart, Meal, Order, Product, PromoCode, Shop, Restaurant, OrderService, User, Admin, Business, Customer
# Inheritance: Meal(Product), Customer(User), Admin(User), Business(User)

# Importing datetime, colors and all classes that we stored in other files
from datetime import datetime, timedelta
from models import shop
from users.admin import Admin
from users.business import Business
from users.customer import Customer
from models.shop import Shop
from models.restaurant import Restaurant
from models.product import Product
from models.meal import Meal
from models.promo_code import PromoCode
from services.order_service import OrderService
from models.colors import red, green, yellow, cyan, bold, reset

# Creating lists to store users, shops, restaurants, and promo codes. And creating default Admin account
admins=[Admin("Administrator", "admin", "admin123")]

shops=[Shop("Tech Store", [Product("MacBook M1 PRO", 10000000), Product("iPhone 18 Pro", 15000000), Product("Charger", 80000), Product("Cable", 45000)]),
         Shop("Book Store", [Product("Tushda kechgan umrlar", 90000), Product("Shamollarda qolgan hislarim", 100000), Product("Otamdan qolgan dalalar", 120000), Product("Dafter hoshiyasidagi bitiklar", 35000)])]

restaurants=[Restaurant("Osh Markazi", [Meal("To'y oshi", 55000, "Milliy taom"), Meal("Zig'ir oshi", 60000, "Milliy taom"), Meal("Coca-Cola", 15000, "Ichimlik")]),
               Restaurant("Tarnov", [Meal("Lag'mon", 65000, "Uyg'ur taomi"), Meal("Somsa", 9000, "Milliy taom"), Meal("Bliss", 13000, "Ichimlik")])]

business=[Business("Businessman", "techstore", "tech1234", "Tech Store", "Shop", shops[0])]
customer=[Customer("Aziz", "aziz", "aziz1234")]
promocodes=[PromoCode("WELCOME10", 10, "Welcome discount")]

# Create the order service to handle customer orders
order_service=OrderService()
# Start order numbering from 1
next_order_id=1

# Combining admin users, business users, and customers into a single list.
def users():
    return admins+business+customer

# Checking if a username is already registered in the system.
# Usernames must be unique across all accounts
def username_exist(username):
    for user in users():
        if user.username.lower()==username.lower():
            return True
    return False

# Checking whether the password meets the minimum security requirements
def strong_password(password):
# A password must contain at least 8 characters and one digit
    if len(password)<8:
        return False
    for character in password:
        if character.isdigit():
            return True
    return False

# Asking user to enter username and password
# If both of them is correct, main menu will be shown based on their account type
def login():
    users = admins+business+customer
    while True:
        username=input("Enter username(or exit): ").strip()
        if username.lower()=="exit":
            return
        password=input("Enter password: ")
        for user in users:
            if user.username==username and user.password==password:
                print(f"{green}Successful login!{reset}")
                if isinstance(user, Admin):
                    admin_menu(user)
                elif isinstance(user, Business):
                    business_menu(user)
                elif isinstance(user, Customer):
                    customer_menu(user)
                return
        print(f"{red}Incorrect username or password{reset}")

# This functions allows new users to create an account 
# It will ask for users' name, username and password for registration
def registration():
    users=admins+business+customer
    print(f"\n{bold}{cyan}=== Registration ==={reset}")
    name=input("Enter your name: ").strip()
    username=input("Enter your username: ").strip()

    if username.lower()=="exit":
        print(f"{red}Username is not allowed{reset}")
        return
    
    if not name or not username:
        print(f"{red}Name and username are required!{reset}")
        return
    
    for user in users:
        if user.username.lower()==username.lower():
            print(f"{red}Username already exists{reset}")
            return
        
    while True:
        password=input("Enter password: ")
        if not strong_password(password):
            print(f"{yellow}Password needs 8 characters and at least 1 digit.{reset}")
            continue

        confirmation=input("Confirm password: ")

        if confirmation!=password:
            print(f"{red}Passwords do not match{reset}")
            continue
        break
# Gets confirmation from user to create an account
    while True:
        print("1. Register")
        print("2. Back")
        choose=input("Choose: ").strip()
        if choose=="1":
            new_customer=Customer(name, username, password)
            customer.append(new_customer)
            print(f"{green}Registration successful! Please log in.{reset}")
            return
        elif choose=="2":
            return
        else:
            print(f"{red}Invalid option!{reset}")

# Shows the numbered list of shops or restaurants
def show_places(places):
    for number, place in enumerate(places, 1):
        print(f"{number}. {place.name}")


# Allows customer to see available shops or restaurants and opens selected place to show its products
def browse(customer_user, places):
    if not places:
        print(f"{yellow}No places available{reset}")
        return
    while True:
        print("Choose a place:")
        show_places(places)
        print("0. Back")
        choose=input("Choose: ").strip()
        if choose=="0":
            return
        if not choose.isdigit() or int(choose)<1 or int(choose)>len(places):
            print(f"{red}Invalid choice{reset}")
            continue
        place=places[int(choose)-1]
        place_menu(customer_user, place)

# Shows the available products at the selected shop or restaurant
# Allow customers to add, view, or remove products from their cart and proceed to checkout when they are ready.
def place_menu(customer_user, place):
    while True:
        print(f"\n{bold}{cyan} ========== {place.name.upper()} =========={reset}")
        place.show_products()
        print("1. Add product to cart")
        print("2. View cart")
        print("3. Remove product from cart")
        print("4. Checkout / Book pickup")
        print("0. Back")
        choose=input("Choose: ").strip()

        if choose=="1":
            name=input("Product name: ").strip()
            product=place.find_product(name)

            if product is None:
                print(f"{red}Product not found{reset}")
                continue
            amount=input("Quantity: ").strip()

            if amount.isdigit() and int(amount)>0:

                if customer_user.cart.add(product, int(amount), place.name):
                    print(f"{green}Added!{reset}")
                else:
                    print(f"{yellow}Your cart contains products from {customer_user.cart.place_name}.{reset}")
                    print(f"{yellow}Complete your current order or empty your cart first.{reset}")

            else:
                print(f"{yellow}Enter a positive quantity{reset}")

        elif choose=="2":
            customer_user.cart.show()

        elif choose=="3":
            name=input("Remove product: ").strip()
            if customer_user.cart.remove(name):
                print(f"{green}Removed!{reset}")
            else:
                print(f"{red}Not in cart{reset}")

        elif choose=="4":
            checkout(customer_user, place)

        elif choose=="0":
            return
        
        else:
            print(f"{red}Invalid choice{reset}")

# Process the customer's shopping cart and applys any valid promocode
# Shows estimate preparation time and allows the user to select the pickup time
# Creates an order once user fills everything up
def checkout(customer_user, place):
    global next_order_id

    if customer_user.cart.is_empty():
        print(f"{yellow}Cart is empty.{reset}")
        return
    if customer_user.cart.place_name!=place.name:
        print(f"{red}Your cart belongs to {customer_user.cart.place_name}.{reset}")
        return
    
    customer_user.cart.show()
    code=input("Promocode (Enter to skip): ").upper().strip()
    promo=None

    for item in promocodes:
        if item.code==code:
            promo=item

    if code and promo is None:
        print(f"{red}Promocode not found{reset}")
    minutes=order_service.estimate_preparation(customer_user.cart)

    print("Preparation time:", minutes, "minutes")
    print("1. Order now")
    print("2. Schedule pickup today")

    choose=input("Choose: ").strip()
    
    scheduled_time = None

    if choose=="2":
        while True:
            pickup_time=input("Pickup time (04:30 PM or exit): ").strip()

            if pickup_time.lower() =="exit":
                return
            
            try:
                pickup_time=datetime.strptime(pickup_time, "%I:%M %p").time()
                scheduled_time=datetime.combine(datetime.now().date(), pickup_time)

                if scheduled_time<datetime.now() + timedelta(minutes=minutes):
                    print(f"{yellow}Pickup time is too soon{reset}")
                    continue

                break

            except ValueError:
                print(f"{red}Invalid time format{reset}")
                continue
            
    elif choose!="1":
        print(f"{yellow}Cancelled{reset}")
        return
    
    order=order_service.checkout(customer_user, place.name, next_order_id, promo, scheduled_time)
    if order is not None:
        next_order_id += 1
        print(f"{bold}{green}Order placed successfully!{reset}")
        order.show()

# Shows users' order history and current order status
# Allows user to cancel active order with using order ID
def customer_orders(customer_user):
    if not customer_user.orders:
        print(f"{yellow}No orders yet{reset}")
        return
    for order in customer_user.orders:
        order.show()

    choose=input("Order ID to cancel (Enter to go back): ").strip()

    if not choose:
        return

    if not choose.isdigit():
        print(f"{red}Invalid order ID{reset}")
        return

    if order_service.cancel_order(customer_user, int(choose)):
        print(f"{yellow}Order cancelled{reset}")
    else:
        print(f"{red}Active order not found{reset}")

# Shows all available options for customers
# Customers can see stores, and they can manage orders or available view promocodes
# They can also contact Customer Support and report if their product has defects or something is wrong with order
def customer_menu(customer_user):
    while True:
        print(f"\n{bold}{cyan}=== CUSTOMER MENU ==={reset}")
        print("1. Shops")
        print("2. Restaurants")
        print("3. My orders")
        print("4. Support")
        print("5. Promo codes")
        print("6. Log out")
        print("7. Exit")

        choose=input("Choose: ").strip()
        if choose=="1":
            browse(customer_user, shops)

        elif choose=="2":
            browse(customer_user, restaurants)

        elif choose=="3":
            customer_orders(customer_user)

        elif choose=="4":
            message=input("Your request: ").strip()

            if message:
                customer_user.reports.append(message)
                print(f"{green}Request sent{reset}")
            else:
                print(f"{yellow}Request cannot be empty{reset}")

            if message:
                customer_user.reports.append(message)
                print(f"{green}Request sent{reset}")

        elif choose=="5":
            if not promocodes:
                print(f"{yellow}No promo codes available{reset}")
            else:
                for promo in promocodes:
                    print(promo.code, "-", promo.discount, "% off")

        elif choose=="6":
            print("Logged out")
            return
        
        elif choose=="7":
            print(f"{bold}{green}\nThank you for using Pick It Up!{reset}")
            print(f"{bold}{green}We look forward to seeing you again!{reset}")
            raise SystemExit
        
        else:
            print(f"{red}Invalid choice{reset}")

# Allows Admin user to create business account for shop or restaurant managers and owners based on their business type
def create_business():
    print(f"\n{bold}{cyan}=== Create Business User ==={reset}")
    name=input("Owner name: ").strip()
    
    username=input("Username: ").strip()
    if username.lower()=="exit":
        print(f"{red}Username is not allowed{reset}")
        return
    
    business_name=input("Business name: ").strip()

    if not name or not username or not business_name or username_exist(username):
        print(f"{yellow}Missing information or username already exists{reset}")
        return
    
    print("1. Shop")
    print("2. Restaurant")
    kind=input("Choose: ").strip()
    if kind!="1" and kind!="2":
        print(f"{red}Invalid choice{reset}")
        return
    places=shops if kind=="1" else restaurants
    for place in shops+restaurants:
        if place.name.lower()==business_name.lower():
            print(f"{red}Business name already exists{reset}")
            return
        
    password=input("Password: ")
    if not strong_password(password):
        print(f"{red}Weak password{reset}")
        return
    if kind=="1":
        place=Shop(business_name)
        business_type="Shop"
    else:
        place=Restaurant(business_name)
        business_type="Restaurant"
    places.append(place)
    new_business=Business(name, username, password, business_name, business_type, place)
    business.append(new_business)
    print(f"{green}Business user created!{reset}")

# Allows Admin user to view, create or remove business accounts
# When bussiness account will be removed from the list, the business user's shop or restaurant will be removed too
def manage_business_users():
    while True:

        print(f"\n{bold}{cyan}=== Business Users ==={reset}")
        print("1. View business users")
        print("2. Create business user")
        print("3. Remove business user")
        print("0. Back")

        choose=input("Choose: ").strip()

        if choose=="1":
            if not business:
                print(f"{yellow}No business users available{reset}")
            else:
                for user in business:
                    print(user.username, "-", user.business_name)

        elif choose=="2":
            create_business()

        elif choose=="3":
            username=input("Username to remove: ").strip()
            found=False

            for user in business:
                if user.username==username:
                    business.remove(user)

                    if user.business_type=="Shop":
                        shops.remove(user.place)

                    else:
                        restaurants.remove(user.place)
                    found=True

                    print(f"{green}User has been removed{reset}")
                    break

            if not found:
                print(f"{red}User not found{reset}")

        elif choose=="0":
            return
        
        else:
            print(f"{red}Invalid choice{reset}")

# Allows the administrator to register a customer manually
# Checks the username and password before creating the account
def create_customer():
    print(f"\n{bold}{cyan}=== Create Customer User ==={reset}")

    name=input("Name: ").strip()
    username=input("Username: ").strip()

    if not name or not username:
        print(f"{red}Missing information{reset}")
        return

    if username_exist(username):
        print(f"{red}Username already exists{reset}")
        return

    if username.lower()=="exit":
        print(f"{red}Username is not allowed{reset}")
        return

    password=input("Password: ")

    if not strong_password(password):
        print(f"{red}Weak password{reset}")
        return

    new_customer=Customer(name, username, password)
    customer.append(new_customer)

    print(f"{green}Customer user created!{reset}")

# Allows Admin user to view, create, or remove customer user accounts
def manage_customers():
    while True:
        print(f"\n{bold}{cyan}=== Customer Users ==={reset}")
        print("1. View customer users")
        print("2. Create customer user")
        print("3. Remove customer user")
        print("0. Back")

        choose=input("Choose: ").strip()

        if choose=="1":
            if not customer:
                print(f"{yellow}No customers available{reset}")
            else:
                for user in customer:
                    print(user.username, "-", user.name)
        
        elif choose=="2":
            create_customer()

        elif choose=="3":
            username=input("Username to remove: ").strip()
            found=False
            for user in customer:
                if user.username==username:
                    customer.remove(user)
                    found=True
                    print(f"{green}User has been removed{reset}")
                    break
            if not found:
                print(f"{red}User not found{reset}")

        elif choose=="0":
            return

        else:
            print(f"{red}Invalid choice{reset}")

# Allow the administrator to view, add, and remove promotional codes
# This function also prevents duplicate promocodes and invalid discounts
def manage_promocodes():
    while True:
        print(f"\n{bold}{cyan}=== Manage Promo Codes ==={reset}")
        print("1. View promo code")
        print("2. Add promo code")
        print("3. Remove promo code")
        print("0. Back")

        choose=input("Choose: ").strip()

        if choose=="1":
            if not promocodes:
                print(f"{yellow}No promo codes available{reset}")
            else:
                for promocode in promocodes:
                    print(f"- {promocode.code} | {promocode.discount}% discount")

        elif choose=="2":
            code=input("New promocode: ").strip().upper()
            percent=input("Discount (1-100): ").strip()
            if not code or not percent.isdigit() or not 1<=int(percent)<= 100:
                print(f"{red}Invalid code or discount{reset}")
                continue
            found=False
            for promocode in promocodes:
                if promocode.code==code:
                    found=True
            if found:
                print(f"{red}This promocode already exists{reset}")
            else:
                promocodes.append(PromoCode(code, int(percent), "Discount"))
                print(f"{green}Added{reset}")

        elif choose=="3":
            code=input("Remove promocode: ").strip().upper()
            found=False

            for promocode in promocodes:
                if promocode.code==code:
                    promocodes.remove(promocode)
                    found=True
                    print(f"{green}Removed{reset}")
                    break

            if not found:
                print(f"{red}Promo code not found{reset}")

        elif choose=="0":
            return
        else:
            print(f"{red}Invalid choice{reset}")

# Collects orders from all registered customers into a single list
# This allows administrators and businesses to access relevant orders
def all_orders():
    orders=[]
    for user in customer:
        for order in user.orders:
            orders.append(order)
    return orders

# Allows Admin to view customer and business requests separately
def support_requests():
    while True:
        print(f"\n{bold}{cyan}=== SUPPORT REQUESTS ==={reset}")
        print("1. View customer requests")
        print("2. View business requests")
        print("0. Back")

        choose=input("Choose: ").strip()

        if choose=="1":
            found=False

            for user in customer:
                for message in user.reports:
                    print(user.username, ":", message)
                    found=True

            if not found:
                print(f"{yellow}No customer requests{reset}")

        elif choose=="2":
            found=False

            for user in business:
                for message in user.reports:
                    print(user.business_name, ":", message)
                    found=True

            if not found:
                print(f"{yellow}No business requests{reset}")

        elif choose=="0":
            return

        else:
            print(f"{red}Invalid choice{reset}")

# Shows the Admin Menu
# Admin can manage users, promocodes, customer requests and also monitors Revenue and all orders
def admin_menu(admin_user):
    while True:
        print(f"\n{bold}{cyan}=== ADMIN MENU ==={reset}")
        print("1. Manage business users")
        print("2. Manage customer users")
        print("3. Manage promocodes")
        print("4. Support requests")
        print("5. Revenue")
        print("6. All orders")
        print("7. Log out")
        print("8. Exit")

        choose=input("Choose: ").strip()

        if choose=="1":
            manage_business_users()

        elif choose=="2":
            manage_customers()

        elif choose=="3":
            manage_promocodes()

        elif choose=="4":
            support_requests()

        elif choose=="5":
            total=0
            for order in all_orders():
                if order.status!="Cancelled":
                    total+=order.total
            print("Revenue:", total, "UZS")

        elif choose=="6":
            orders=all_orders()

            if not orders:
                print(f"{yellow}No orders available{reset}")
            else:
                for order in orders:
                    order.show()

        elif choose=="7":
            print("Logged out")
            return
        
        elif choose=="8":
            print(f"{bold}{green}\nBehind every great project is great leader!{reset}")
            print(f"{bold}{green}See you soon, friend!{reset}")
            raise SystemExit
        
        else:
            print(f"{red}Invalid choice{reset}")

# Allows business user to manage products, they can add or remove products
# Checks product name and price before adding
def manage_products(business_user):
    place=business_user.place

    while True:
        print(f"\n{bold}{cyan}=== Manage Products ==={reset}")
        print("1. View products")
        print("2. Add product")
        print("3. Remove product")
        print("0. Back")

        choose=input("Choose: ").strip()

        if choose=="1":
            place.show_products()

        elif choose=="2":
            name=input("Product name: ").strip()
            price_text=input("Price in UZS: ").strip()
            if not name or place.find_product(name) is not None:
                print(f"{red}Same or invalid name{reset}")
                continue
            try:
                price = float(price_text)
            except ValueError:
                print(f"{red}Invalid price{reset}")
                continue
            if price<=0:
                print(f"{yellow}Price must be positive number{reset}")
                continue
            if business_user.business_type=="Restaurant":
                category=input("Meal: ").strip()
                product=Meal(name, price, category)
            else:
                product=Product(name, price)
            place.products.append(product)
            print(f"{green}Product added{reset}")

        elif choose=="3":
            name=input("Product name to remove: ").strip()
            product=place.find_product(name)
            if product is None:
                print(f"{red}Product is not available{reset}")
            else:
                place.products.remove(product)
                print(f"{green}Product has been removed{reset}")

        elif choose=="0":
            return
        
        else:
            print(f"{red}Invalid choice{reset}")

# Allow business users to update the status of their shop or restaurant orders
def update_order_status(business_user):
    orders=[]

    for order in all_orders():
        if order.place_name == business_user.place.name:
            if order.status in ["Active", "Ready"]:
                orders.append(order)
    
    if not orders:
        print(f"{yellow}No orders to update{reset}")
        return
    
    for order in orders:
        order.show()

    choose=input("Enter order ID (or 0): ").strip()

    if choose=="0":
        return
    
    if not choose.isdigit():
        print(f"{red}Invalid order ID{reset}")
        return
    
    for order in orders:
        if order.order_id==int(choose):
            print(f"Current status: {order.colored_status()}")

            if order.status=="Active":
                print("1. Mark as Ready")

            elif order.status=="Ready":
                print("1. Mark as Completed")

            print("0. Back")
            option=input("Choose: ").strip()

            if option=="1":
                if order.status=="Active":
                    order.mark_ready()

                elif order.status=="Ready":
                    order.complete()

                print(f"{green}Order status updated successfully!{reset}")
                print(f"Order status: {order.colored_status()}")

            elif option!="0":
                print(f"{red}Invalid choice{reset}")

            return
    
    print(f"{red}Order not found{reset}")

# Shows available options for business users
# They can manage products, view orders of their shop or restaurant, update status of orders 
def business_menu(business_user):
    while True:
        print(f"\n{bold}{cyan}=== BUSINESS MENU ==={reset}")
        print("1. Manage products")
        print("2. View orders")
        print("3. Update order status")
        print("4. Business information")
        print("5. Support")
        print("6. Log out")
        print("7. Exit")

        choose=input("Choose: ").strip()

        if choose=="1":
            manage_products(business_user)

        elif choose=="2":
            found=False

            for order in all_orders():
                if order.place_name==business_user.place.name:
                     order.show()
                     found=True

                if not found:
                    print(f"{yellow}No orders for your business yet{reset}")

        elif choose=="3":
            update_order_status(business_user)

        elif choose=="4":
            print("Business:", business_user.business_name)
            print("Type:", business_user.business_type)
            print("Owner:", business_user.name)

        elif choose=="5":
            message=input("Your request: ").strip()

            if message:
                business_user.reports.append(message)
                print(f"{green}Request sent{reset}")
            else:
                print(f"{yellow}Request cannot be empty{reset}")

        elif choose=="6":
            print("Logged out")
            return
        
        elif choose=="7":
            print(f"{bold}{green}\nYour success is our success!{reset}")
            print(f"{bold}{green}See you soon, friend!{reset}")
            raise SystemExit
        
        else:
            print(f"{red}Invalid choice{reset}")

# Shows the start menu when the application starts
# Allows users to login, create a new account or exit from the app
def main():
    while True:
        print(f"{bold}{cyan}=== PICK IT UP ==={reset}")
        print("1. Login")
        print("2. Create an account")
        print("3. Exit")
        choose=input("Choose: ").strip()

        if choose=="1":
            login()

        elif choose=="2":
            registration()

        elif choose=="3":
            print("See you soon!")
            break

        else:
            print(f"{red}Invalid choice{reset}")

# Starts the application when this file is executed directly
if __name__ == "__main__":main()

