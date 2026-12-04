# read.py
def readProducts():
    products = {}
    try:
        with open("store.txt", "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) != 5:
                    continue
                name, brand, qty, cost, country = parts
                products[name.lower()] = {
                    "brand": brand,
                    "quantity": int(qty),
                    "cost_price": float(cost),
                    "country": country
                }
    except FileNotFoundError:
        print("Error: 'store.txt' file not found.")
    return products
