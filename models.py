class MenuItem:
    def __init__(self, name, price, category, available=True):
        self.name = name
        self.price = price
        self.category = category
        self.available = available

    def __str__(self):
        return f"{self.name} - €{self.price:.2f}"

    def update_price(self, new_price):
        if new_price < 0:
            raise ValueError("Price cannot be negative.")
        self.price = new_price

    def update_availability(self, is_available):
        self.available = is_available

    def apply_discount(self, discount_percentage):
        if not (0 <= discount_percentage <= 100):
            raise ValueError("Discount percentage must be between 0 and 100.")
        discount_amount = self.price * (discount_percentage / 100)
        self.price -= discount_amount