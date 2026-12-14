class MenuItem:
    """A class representing a menu item in a restaurant."""
    def __init__(self, name, price, category, available=True):
        """Initialize a MenuItem instance.
        name: str 
        price: float
        category: str
        available: bool"""
        self.name = name
        self.price = price
        self.category = category
        self.available = available

    def __str__(self):
        """Return a string representation of the menu item."""
        return f"{self.name} - €{self.price:.2f}"

    def update_price(self, new_price):
        """Update the price of the menu item.
        new_price: float"""
        if new_price < 0:
            raise ValueError("Price cannot be negative.")
        self.price = new_price

    def update_availability(self, is_available):
        """Update the availability of the menu item.
        is_available: bool"""
        self.available = is_available

    def apply_discount(self, discount_percentage):
        """Apply a discount to the menu item.
        discount_percentage: float"""
        if not (0 <= discount_percentage <= 100):
            raise ValueError("Discount percentage must be between 0 and 100.")
        discount_amount = self.price * (discount_percentage / 100)
        self.price -= discount_amount


class Order:
    """A class representing a customer's order."""
    def __init__(self, table_number):
        self.table_number = table_number
        self.items = {}
        self.status = "Open"  # Possible statuses: Pending, In Progress, Completed

    def add_item(self, menu_item, quantity):
        """Add an item to the order.
        menu_item: MenuItem
        quantity: int"""
        if not menu_item.available:
            raise ValueError("Item is not available.")
        self.items[menu_item] = self.items.get(menu_item, 0) + quantity

    def remove_item(self, menu_item, quantity=1):
        """Remove an item from the order.
        menu_item: MenuItem
        quantity: int"""
        if menu_item not in self.items:
            raise ValueError("Item not in order.")
        if menu_item in self.items:
            self.items[menu_item] -= quantity
            if self.items[menu_item] <= 0:
                del self.items[menu_item]

    def calculate_total(self):
        """Calculate the total cost of the order."""
        total = 0
        for item, qty in self.items.items():
            total += item.price * qty
        return total

    def __str__(self):
        """Return a string representation of the order."""
        return f"Order for Table {self.table_number}: {len(self.items)} items, Total: €{self.calculate_total():.2f}, Status: {self.status}"

class Bill:
        """A class representing a bill for an order."""
        def __init__(self, order):
            self.order = order
            self.total_amount = order.calculate_total()
            self.paid = False

        def mark_as_paid(self):
            """Mark the bill as paid."""
            self.paid = True

        def __str__(self):
            """Return a string representation of the bill."""
            status = "Paid" if self.paid else "Unpaid"
            return f"Bill for Table {self.order.table_number}: Total: €{self.total_amount:.2f}, Status: {status}"