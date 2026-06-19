import datetime
from typing import List, Optional
from collections import Counter


class FoodItem:
    def __init__(self, name: str, price: float, category: str, popularity: int = 0):
        self.name = name
        self.price = price
        self.category = category
        self.popularity = popularity

    def update_popularity(self, amount: int = 1) -> None:
        self.popularity = max(0, self.popularity + amount)


class Transaction:
    def __init__(self, items: Optional[List[FoodItem]] = None, date: Optional[datetime.date] = None, customer: Optional["Customer"] = None):
        self.items = list(items) if items else []
        self.date = date or datetime.date.today()
        self.customer = customer

    def calculate_total(self) -> float:
        return sum(item.price for item in self.items)

    def compute_total(self) -> float:
        return self.calculate_total()

    def add_item(self, item: FoodItem) -> None:
        self.items.append(item)

    def remove_item(self, item: FoodItem) -> None:
        if item in self.items:
            self.items.remove(item)


class Menu:
    def __init__(self, items: Optional[List[FoodItem]] = None):
        self.items = list(items) if items else []

    def add_item(self, item: FoodItem) -> None:
        self.items.append(item)

    def remove_item(self, item: FoodItem) -> None:
        if item in self.items:
            self.items.remove(item)

    def filter_by_category(self, category: str) -> List[FoodItem]:
        return [item for item in self.items if item.category == category]

    def sort_by_popularity(self, descending: bool = True) -> List[FoodItem]:
        return sorted(self.items, key=lambda item: item.popularity, reverse=descending)


class Customer:
    def __init__(self, name: str, purchase_history: Optional[List[Transaction]] = None):
        self.name = name
        self.purchase_history: List[Transaction] = list(purchase_history) if purchase_history else []

    def verify_identity(self) -> bool:
        return bool(self.name and self.name.strip())

    def add_purchase(self, transaction: Transaction) -> None:
        self.purchase_history.append(transaction)


if __name__ == "__main__":
    # 1. Setup Food Items
    burger = FoodItem("Spicy Burger", 8.99, "Main", 9.8)
    soda = FoodItem("Large Soda", 1.99, "Drinks", 4.0)
    cookie = FoodItem("Choco Cookie", 1.50, "Desserts", 6.9)

    # 2. Menu Logic (Add, Sort, Filter)
    menu = Menu()
    for item in [burger, soda, cookie]:
        menu.add_item(item)

    print("Sorted by Popularity:")
    for item in menu.sort_by_popularity(descending=True):
        print(f" - {item.name} ({item.popularity})")

    print("\nFiltered Drinks:")
    for drink in menu.filter_by_category("Drinks"):
        print(f" - {drink.name}")

    # 3. Transaction Logic (Compute Total)
    customer = Customer("Kush", purchase_history=[])
    order = Transaction(customer=customer)
    order.add_item(burger)
    order.add_item(soda)
    order.add_item(soda)

    # Print order summary: items with quantities and per-item price
    print("\nOrder Items:")
    counts = Counter([item.name for item in order.items])
    for name, qty in counts.items():
        # find the first matching item's price
        price = next(item.price for item in order.items if item.name == name)
        print(f" - {name} x{qty} @ ${price:.2f} each")

    print(f"\nOrder Total: ${order.compute_total():.2f}")