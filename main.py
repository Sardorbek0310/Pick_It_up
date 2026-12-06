from datetime import datetime, timedelta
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

admins=[Admin("Administrator", "admin", "admin123")]
business=[]
customer=[]
shops=[Shop("Tech Store", [Product("MacBook M1 PRO", 10000000), Product("iPhone 18 Pro", 15000000), Product("Charger", 80000), Product("Cable", 45000)]),
         Shop("Book Store", [Product("Tushda kechgan umrlar", 90000), Product("Shamollarda qolgan hislarim", 100000), Product("Otamdan qolgan dalalar", 120000), Product("Dafter hoshiyasidagi bitiklar", 35000)])]
restaurants=[Restaurant("Osh Markazi", [Meal("To'y oshi", 55000, "Milliy taom"), Meal("Zig'ir oshi", 60000, "Milliy taom"), Meal("Coca-Cola", 15000, "Ichimlik")]),
               Restaurant("Tarnov", [Meal("Lag'mon", 65000, "Uyg'ur taomi"), Meal("Somsa", 9000, "Milliy taom"), Meal("Bliss", 13000, "Ichimlik")])]
promocodes=[PromoCode("WELCOME10", 10, "Welcome discount")]
order_service=OrderService()
next_order_id=1

def users():
    return admins+business+customer

def username_exist(username):
    for user in users():
        if user.username.lower()==username.lower():
            return True
    return False

def strong_password(password):
    if len(password)<8:
        return False
    for character in password:
        if character.isdigit():
            return True
    return False

def login():
    users = admins+business+customer
    while True:
        username=input("Enter username(or exit): ")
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

def registration():
    users=admins+business+customer
    print(f"{bold}{cyan}=== Registration ==={reset}")
    name=input("Enter your name: ")
    username=input("Enter your username: ")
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
    while True:
        print("1. Register")
        print("2. Back")
        choose=input("Choose: ")
        if choose=="1":
            new_customer=Customer(name, username, password)
            customer.append(new_customer)
            print(f"{green}Registration successful! Please log in.{reset}")
            return
        elif choose=="2":
            return
        else:
            print(f"{red}Invalid option!{reset}")

def show_places(places):
    for number, place in enumerate(places, 1):
        print(f"{number}. {place.name}")


def browse(customer_user, places):
    while True:
        print("Choose a place:")
        show_places(places)
        print("0. Back")
        choose=input("Choose: ")
        if choose=="0":
            return
        if not choose.isdigit() or int(choose)<1 or int(choose)>len(places):
            print(f"{red}Invalid choice{reset}")
            continue
        place=places[int(choose)-1]
        place_menu(customer_user, place)

def place_menu(customer_user, place):
    while True:
        print(f"\n{bold}{cyan} ========== {place.name.upper()} =========={reset}")
        place.show_products()
        print("1. Add product to cart")
        print("2. View cart")
        print("3. Remove product from cart")
        print("4. Checkout / Book pickup")
        print("0. Back")
        choose=input("Choose: ")

        if choose=="1":
            name=input("Product name: ")
            product=place.find_product(name)
            if product is None:
                print(f"{red}Product not found{reset}")
                continue
            amount=input("Quantity: ")
            if amount.isdigit() and int(amount)>0:
                customer_user.cart.add(product, int(amount))
                print(f"{green}Added!{reset}")
            else:
                print(f"{yellow}Enter a positive quantity{reset}")

        elif choose=="2":
            customer_user.cart.show()

        elif choose=="3":
            name=input("Remove product: ")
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

def checkout(customer_user, place):
    global next_order_id
    if customer_user.cart.is_empty():
        print(f"{yellow}Cart is empty.{reset}")
        return
    customer_user.cart.show()
    code=input("Promo code (Enter to skip): ").upper()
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
    choose=input("Choose: ")
    scheduled_time = None
    if choose=="2":
        while True:
            pickup_time=input("Pickup time (04:30 PM or exit): ")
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

def customer_orders(customer_user):
    if not customer_user.orders:
        print(f"{yellow}No orders yet{reset}")
        return
    for order in customer_user.orders:
        order.show()
    choose=input("Order ID to cancel (Enter to go back): ")
    if choose.isdigit():
        if order_service.cancel(customer_user, int(choose)):
            print(f"{yellow}Order cancelled{reset}")
        else:
            print(f"{red}Active order not found{reset}")

def customer_menu(customer_user):
    while True:
        print(f"{bold}{cyan}=== CUSTOMER MENU ==={reset}")
        print("1. Shops")
        print("2. Restaurants")
        print("3. My orders")
        print("4. Support")
        print("5. Promo codes")
        print("6. Log out")
        print("7. Exit")

        choose=input("Choose: ")
        if choose=="1":
            browse(customer_user, shops)

        elif choose=="2":
            browse(customer_user, restaurants)

        elif choose=="3":
            customer_orders(customer_user)

        elif choose=="4":
            message = input("Your request: ")

            if message:
                customer_user.reports.append(message)
                print("Request sent")

        elif choose=="5":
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

def create_business():
    print(f"{bold}{cyan}=== Create Business User ==={reset}")
    name=input("Owner name: ")
    username=input("Username: ")
    business_name=input("Business name: ")
    if not name or not username or not business_name or username_exist(username):
        print(f"{yellow}Missing information or username already exists{reset}")
        return
    
    print("1. Shop")
    print("2. Restaurant")
    kind=input("Choose: ")
    if kind!="1" and kind!="2":
        print(f"{red}Invalid choice{reset}")
        return
    places=shops if kind=="1" else restaurants
    for place in places:
        if place.name.lower()==business_name.lower():
            print("Business name already exists")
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

def manage_business_users():
    while True:
        print(f"{bold}{cyan}=== Business Users ==={reset}")
        for user in business:
            print(user.username, "-", user.business_name)
        print("1. Create business user")
        print("2. Remove business user")
        print("0. Back")
        choose=input("Choose: ")
        if choose=="1":
            create_business()
        elif choose=="2":
            username=input("Username to remove: ")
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

def manage_customers():
    print(f"{bold}{cyan}=== Customer Users ==={reset}")
    for user in customer:
        print(user.username, "-", user.name)
    username=input("Username to remove: ")
    if username:
        for user in customer:
            if user.username==username:
                customer.remove(user)
                print(f"{green}User has been removed{reset}")
                return
        print(f"{red}User not found{reset}")

def manage_promocodes():
    while True:
        for promocode in promocodes:
            print(promocode.code, "-", promocode.discount, "%")
        print("1. Add promo code")
        print("2. Remove promo code")
        print("0. Back")
        choose=input("Choose: ")
        if choose=="1":
            code=input("New promocode: ").strip().upper()
            percent=input("Discount (1-100): ")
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
        elif choose=="2":
            code=input("Remove promocode: ").strip().upper()
            for promocode in promocodes:
                if promocode.code==code:
                    promocodes.remove(promocode)
                    print(f"{green}Removed{reset}")
                    break
        elif choose=="0":
            return
        else:
            print(f"{red}Invalid choice{reset}")

def all_orders():
    orders=[]
    for user in customer:
        for order in user.orders:
            orders.append(order)
    return orders

def admin_menu(admin_user):
    while True:
        print(f"{bold}{cyan}=== ADMIN MENU ==={reset}")
        print("1. Manage business users")
        print("2. Manage customer users")
        print("3. Manage promocodes")
        print("4. Customer requests")
        print("5. Revenue")
        print("6. All orders")
        print("7. Log out")
        print("8. Exit")
        choose=input("Choose: ")
        if choose=="1":
            manage_business_users()
        elif choose=="2":
            manage_customers()
        elif choose=="3":
            manage_promocodes()
        elif choose=="4":
            for user in customer:
                for message in user.reports:
                    print(user.username, ":", message)
        elif choose=="5":
            total=0
            for order in all_orders():
                if order.status!="Cancelled":
                    total+=order.total
            print("Revenue:", total, "UZS")
        elif choose=="6":
            for order in all_orders():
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

def manage_products(business_user):
    place=business_user.place
    while True:
        print(f"{bold}{cyan}=== Manage Products ==={reset}")
        place.show_products()
        print("1. Add product")
        print("2. Remove product")
        print("0. Back")
        choose=input("Choose: ")

        if choose=="1":
            name=input("Product name: ")
            price_text=input("Price in UZS: ")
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
                category=input("Meal: ")
                product=Meal(name, price, category)
            else:
                product=Product(name, price)
            place.products.append(product)
            print(f"{green}Product added{reset}")

        elif choose=="2":
            name=input("Product name to remove: ")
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

def business_menu(business_user):
    while True:
        print(f"{bold}{cyan}=== BUSINESS MENU ==={reset}")
        print("1. Manage products")
        print("2. View my orders")
        print("3. Business information")
        print("4. Log out")
        print("5. Exit")
        choose=input("Choose: ")
        if choose=="1":
            manage_products(business_user)

        elif choose=="2":
            for order in all_orders():
                if order.place_name==business_user.place.name:
                    order.show()

        elif choose=="3":
            print("Business:", business_user.business_name)
            print("Type:", business_user.business_type)
            print("Owner:", business_user.name)

        elif choose=="4":
            print("Logged out")
            return
        
        elif choose=="5":
            print(f"{bold}{green}\nYour success is our success!{reset}")
            print(f"{bold}{green}See you soon, friend!{reset}")
            raise SystemExit
        
        else:
            print(f"{red}Invalid choice{reset}")

def main():
    while True:
        print(f"{bold}{cyan}=== PICK IT UP ==={reset}")
        print("1. Login")
        print("2. Create an account")
        print("3. Exit")
        choose=input("Choose: ")

        if choose=="1":
            login()

        elif choose=="2":
            registration()

        elif choose=="3":
            print("See you soon!")
            break

        else:
            print(f"{red}Invalid choice{reset}")

if __name__ == "__main__":main()

