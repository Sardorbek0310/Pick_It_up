# Pick It Up

A ordering and pickup reservation system for local shops and restaurants.
Coding language: Python

# Team Members
 
B0610004 - Alimkulov Sardorbek 
B0610001 - Isroilov Muhammad Amin
B0610007 - Shamsiyev Azizxon 
B0610014 - Fayzullayev Oybekjon 
B0610015 - Shobilolov Abduvorisbek 
B0610019 - Alijonov Abdumumin

## About the Project

Pick It Up is a application designed to help customers order products and meals in advance, schedule pickup times, and reduce unnecessary waiting in queues. It also provides businesses with tools to manage their products, view orders and control them, while administrators manage the platform.

The project demonstrates Object-Oriented Programming (OOP) through a practical ordering system with three user roles: Customer, Business, and Administrator.

## Features

### Customer
- Create an account and log in.
- Search for shops, restaurants, products, and meals.
- Add products to the shopping cart or remove unnecessary ones.
- Apply promo codes.
- Place orders to pick up now or schedule pickup.
- View estimated preparation and pickup times.
- View order history and cancel active orders.
- Contact support if something is wrong.

### Business
- Log in using an administrator-created account.
- View, add, and remove products or meals.
- Set product prices and meal categories.
- View orders related to your business.
- View business and owner information.

### Administrator
- Create and remove business accounts.
- View and remove customer accounts.
- View and add promo codes.
- Review customer support requests.
- View all customer orders.
- Monitor the total value of non-cancelled orders.

## Ordering and Pickup

Customers select products, review their cart, optionally apply a promo code, and choose a pickup option:

- Order now (ASAP): The pickup time is calculated automatically.
- Scheduled pickup: Customers select a time later on the same day. The system compares the time against the estimated preparation duration.

Products have a default preparation time of 10 minutes, while meals have a default of 15 minutes. The estimated preparation time is the longest preparation time in the cart plus two minutes for each additional distinct cart item.

A fixed service fee of 2,000 UZS is added to each order after any promotional discount.

| Example | Amount |
| --- | ---: |
| Cart total | 100,000 UZS |
| Discount (10%) | -10,000 UZS |
| Subtotal after discount | 90,000 UZS |
| Service fee | 2,000 UZS |
| Final total | 92,000 UZS |

## Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- Python datetime and timedelta
- Lists and dictionaries for in-memory data storage
- ANSI escape codes for colored terminal output
- Git and GitHub for version control and collaboration

No third-party Python packages are required.

## Project Structure

- models/ — Core entities, shopping cart, orders, promo codes, and terminal colors.
- services/ — Order processing, preparation time estimation, and cancellation logic.
- users/ — Base user class and role classes.
- main.py — Application entry point, authentication, and interactive menus.

## Installation and Usage

### Requirements

- Python 3
- Git (for cloning the repository)

### Getting Started

Clone the repository:
git clone https://github.com/Sardorbek0310/Pick_It_up.git
Navigate to the project directory:
cd Pick_It_up
Run the application:
python3 main.py
On Windows, use python main.py if python3 is unavailable.

### Demo Access

The application starts with sample shops, restaurants, and products. Customers can create an account through the main menu. Business accounts are created by the administrator.

The built-in administrator account is for local demonstration only:

- Username: admin
- Password: admin123

The built-in business account is for local demonstration only:

- Username: techstore
- Password: tech1234

The built-in customer account is for local demonstration only:

- Username: aziz
- Password: aziz1234

Demo promo code: WELCOME10 (10% discount).

## Current Limitations

This is an educational prototype, not a production ordering platform. Data is stored in memory and resets when the app restarts. Authentication uses plain-text passwords, and there is no database, payment processing, or online synchronization. The current cart is not restricted to a single shop or restaurant. Promo code removal also has a known implementation issue.

## Development Team

- Sardorbek Alimkulov
- Abdumumin Alijonov
- Muhammad Amin Isroilov
- Abduvoris Shobilolov
- Oybekjon Fayzullayev
- Azizxon Shamsiyev

## License

This project is licensed under the [MIT License](LICENSE).
Copyright (c) 2026 Pick It Up copyright holders, as listed in the LICENSE file.
