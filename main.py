from models import MenuItem, Order, Bill
from restaurant import Restaurant
from storage import load_menu

def main():
    """Run the restaurant system."""
    restaurant = Restaurant("Kelly's Kitchen")
    restaurant.menu = load_menu("data/menu.csv")
    print(f"Welcome to {restaurant.name}!")
    while True:
        print("\n1. View menu")
        print("2. Place order")
        print("3. View orders")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            restaurant.menu.display_menu()
        elif choice == "4":
            print("Goodbye!")
            break
        elif choice == "2":
            table_number = int(input("Enter table number: "))
            order = Order(table_number)
            while True:
                item_name = input("Enter item name to add (or 'done' to finish): ")
                if item_name.lower() == 'done':
                    break
                menu_item = restaurant.menu.find_item(item_name)
                if menu_item:
                    quantity = int(input(f"Enter quantity for {menu_item.name}: "))
                    try:
                        order.add_item(menu_item, quantity)
                        print(f"Added {quantity} x {menu_item.name} to order.")
                    except ValueError as e:
                        print(e)
                else:
                    print(f"Item '{item_name}' not found in the menu.")
            restaurant.add_order(order)
            print(f"Order for table {table_number} placed successfully.")
            bill = Bill(order)
            print(bill)
        elif choice == "3":
            restaurant.display_orders()
            

if __name__ == "__main__":
    main()