# operation.py
from read import readProducts
from write import updateProductFile, generateFormattedInvoice

def printProductDetails():
    products = readProducts()
    print("\nAvailable Products:")
    print(f"{'Name':<20}{'Brand':<15}{'Qty':<6}{'Selling Price':<15}{'Country'}")
    print("-" * 70)
    for name, details in products.items():
        selling_price = details['cost_price'] * 2
        print(f"{name.title():<20}{details['brand']:<15}{details['quantity']:<6}{selling_price:<15}{details['country']}")

def handlePurchase():
    products = readProducts()
    if not products:
        return
    customer = input("Enter customer name: ").strip().title()
    address = input("Enter customer address: ").strip()
    purchased_items = []

    while True:
        product_name = input("Enter product name to purchase: ").strip().lower()
        if product_name not in products:
            print("Product not found.")
            continue

        product = products[product_name]
        print(f"Available: {product['quantity']}")
        try:
            qty = int(input("Enter quantity to buy: "))
            if qty <= 0:
                print("Quantity must be a positive number.")
                continue
        except ValueError:
            print("Invalid quantity.")
            continue

        free = qty // 3
        total_required = qty + free

        if total_required > product['quantity']:
            print(f"Not enough stock. You can buy up to {product['quantity'] - (product['quantity'] // 4)} units.")
            continue

        product['quantity'] -= total_required
        selling_price = product['cost_price'] * 2

        purchased_items.append({
            "name": product_name,
            "brand": product['brand'],
            "qty": qty,
            "price": selling_price
        })

        more = input("Buy more? (y/n): ").strip().lower()
        if more != 'y':
            break

    updateProductFile(products)
    generateFormattedInvoice("Sales", customer, address, purchased_items)

def handleRestock():
    products = readProducts()
    vendor = input("Enter supplier name: ").strip().title()
    address = input("Enter supplier address: ").strip()
    restocked_items = []

    while True:
        product_name = input("Enter product name to restock: ").strip().lower()
        brand = input("Enter brand: ").strip()
        try:
            qty = int(input("Enter quantity: "))
            cost = float(input("Enter cost per item: "))
            if qty <= 0 or cost <= 0:
                print("Quantity and cost must be positive numbers.")
                continue
        except ValueError:
            print("Invalid input.")
            continue
        country = input("Enter country of origin: ").strip()

        if product_name in products:
            products[product_name]['quantity'] += qty
            products[product_name]['cost_price'] = cost
        else:
            products[product_name] = {
                "brand": brand,
                "quantity": qty,
                "cost_price": cost,
                "country": country
            }

        restocked_items.append({
            "name": product_name,
            "brand": brand,
            "qty": qty,
            "price": cost
        })

        more = input("Restock more? (y/n): ").strip().lower()
        if more != 'y':
            break

    updateProductFile(products)
    generateFormattedInvoice("Restock", vendor, address, restocked_items)
