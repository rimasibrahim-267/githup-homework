inventory = {
    "apple": 10,
    "banana": 5,
    "orange": 8
}

orders = [
    ("apple", 3),
    ("banana", 2),
    ("milk", 1)
]

for product, qty in orders:

    match (product, qty):

        case (product, qty) if product not in inventory:
            print(f"{product}: not in inventory")

        case (product, qty) if inventory[product] >= qty:
            inventory[product] -= qty

            print(
                f"{product}: shipped {qty}, "
                f"{inventory[product]} left"
            )

        case (product, qty):
            print(
                f"{product}: only {inventory[product]} "
                f"in stock, cannot ship {qty}")