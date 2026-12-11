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