import csv
from restaurant import Menu

from models import MenuItem

def load_menu(file_path):
    """Load menu items from a CSV file and return a Menu instance.
    file_path: str
    Returns: Menu"""
    menu = Menu()
    try:
        with open(file_path, mode='r', newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                name = row['name']
                price = float(row['price'])
                category = row['category']
                available = row['available'].lower() == 'true'
                menu_item = MenuItem(name, price, category, available)
                menu.add_item(menu_item)
    except FileNotFoundError:
        print(f"File {file_path} not found.")
    except KeyError as e:
        print(f"Missing expected column in CSV: {e}")
    except ValueError as e:
        print(f"Error processing CSV data: {e}")
    return menu
