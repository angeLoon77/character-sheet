Max_Itens=6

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

        free_slots=max(0,Max_Itens - sum(self.items.values()))
        if quantity > free_slots:
            raise ValueError(
                f"Inventory is full:it holds {Max_Itens} itens in total"
                f"and has room for {free_slots} more.")
            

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

    data = inv.to_dict()
    new = Inventory.from_dict(data)

    new.add_item("sword", 1)
    print(inv.list_items())
