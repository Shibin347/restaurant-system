Restaurant Management System

This is a python program to manage Menu, Orders and Bills, It can load menu, take orders accoding to the table number and return the bill after the order completion accoding to each order.

To run this program use:

python3 main.py

Project Structure

- main.py - Here we run the main system of menu.
- models.py - MenuItem, Orders and Bills classes are managed in this section.
- restaurant.py - The Menu and Restaurant classes are managed in this section.
- storage.py - This section loads the menu data from the menu.csv section.
- data/menu.csv - The items names, prices, availability all are mentioned in this section.


Features

- View the menu with prices and availability
- Place an order by table number
- View all order
- Generate a bill for an order, with paid/unpaid status
- Menu items are loaded from a CSV file