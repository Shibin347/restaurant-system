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