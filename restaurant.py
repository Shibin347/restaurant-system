from models import MenuItem

class Menu:
    """A class representing a restaurant menu."""

    def __init__(self):
        """Initialize a Menu instance."""
        self.items = []

    def add_item(self, menu_item):
        """Add a MenuItem to the menu.
        menu_item: MenuItem"""
        if not isinstance(menu_item, MenuItem):
            raise TypeError("menu_item must be an instance of MenuItem.")
        self.items.append(menu_item)

    def find_item(self, name):
        """Find a MenuItem by name.
        name: str
        Returns: MenuItem or None"""
        for item in self.items:
            if item.name.lower() == name.lower():
                return item
        return None

    def remove_item(self, name):
        """Remove a MenuItem by name.
        name: str"""
        item = self.find_item(name)
        if item:
            self.items.remove(item)
        else:
            raise ValueError(f"MenuItem with name '{name}' not found.")

    def display_menu(self):
        """Display the menu items."""
        if not self.items:
            print("The menu is currently empty.")
            return
        for item in self.items:
            availability = "Available" if item.available else "Not Available"
            print(f"{item} - {availability}")


class Restaurant:
    """A class representing a restaurant."""

    def __init__(self, name):
        """Initialize a Restaurant instance.
        name: str"""
        self.name = name
        self.menu = Menu()
        self.orders = []

    def add_order(self, order):
        """Add an Order to the restaurant.
        order: Order"""
        self.orders.append(order)

    def display_orders(self):
        """Display all orders."""
        if not self.orders:
            print("No orders have been placed yet.")
            return
        for order in self.orders:
            print(f"Table {order.table_number} - Status: {order.status}")
            for item, quantity in order.items.items():
                print(f"  {item} x{quantity}")

    def find_order(self, table_number):
        """Find an Order by table number.
        table_number: int
        Returns: Order or None"""
        for order in self.orders:
            if order.table_number == table_number:
                return order
        return None