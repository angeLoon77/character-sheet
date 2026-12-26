max_items = 6


class Inventory():
    def __init__(self, items=None):
        if items is None:
            self.items = {}
        else:
            self.items = dict(items)

    def add_item(self, name, quantity=1):
        if quantity <= 0:
            raise ValueError("The quantity cannot be less or equal to 0")

        name = name.strip().lower()

        if not name:
            raise ValueError("The item name cannot be empty")

        free_slots = max(0, max_items - sum(self.items.values()))
        if quantity > free_slots:
            raise ValueError(
                f"Cannot add {quantity} {name} item(s): only {free_slots} free")

        self.items[name] = self.items.get(name, 0) + quantity

    def remove_item(self, name, quantity=1):
        if quantity <= 0:
            raise ValueError("The quantity cannot be less or equal to 0")

        name = name.strip().lower()

        if name not in self.items:
            raise ValueError("This item is not on your inventory!")

        if quantity > self.items[name]:
            raise ValueError("You can't remove more items than you have")

        self.items[name] -= quantity

        if self.items[name] == 0:
            del self.items[name]

    def list_items(self):
        return list(self.items.items())

    def to_dict(self):
        return dict(self.items)

    @classmethod
    def from_dict(cls, data):
        return cls(data)


if __name__ == "__main__":
    inv = Inventory()
    inv.add_item("potion", 5)

    # 1. nome vazio: deve falhar
    try:
        inv.add_item(" ", 1)
    except ValueError as err:
        print(f"Error: {err}")

    # 2. passa do limite (5 + 2 > 6): deve falhar
    try:
        inv.add_item("potion", 2)
    except ValueError as err:
        print(f"Error: {err}")
    print("depois dos erros:", inv.list_items())    # continua 5 potions

    # 3. ida e volta
    data = inv.to_dict()
    new = Inventory.from_dict(data)
    new.add_item("sword", 1)                         # 5 + 1 = 6, cabe

    print("inv:", inv.list_items())                  # só as 5 potions
    print("new:", new.list_items())                  # 5 potions e 1 sword