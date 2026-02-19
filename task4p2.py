def check_inventory(products):
    for product, stock in products.items():
        if stock < 15:
            print(f"{product} → Reorder Alert ⚠")
        else:
            print(f"{product} → Stock OK ✅")


inventory = {
    "Apples": 10,
    "Bananas": 25,
    "Oranges": 12,
    "Mangoes": 30
}

check_inventory(inventory)
