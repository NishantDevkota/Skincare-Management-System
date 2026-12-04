# write.py
import datetime
import random

def updateProductFile(products):
    with open("store.txt", "w") as file:
        for name, details in products.items():
            line = f"{name},{details['brand']},{details['quantity']},{details['cost_price']},{details['country']}\n"
            file.write(line)

def generateFormattedInvoice(bill_type, party_name, address, items, contact="041-6547598", email="info@wecare.com", staff_name="Aayush", payment_mode="Cash"):
    date_today = datetime.date.today()
    invoice_number = random.randint(10000, 99999)
    total_before_vat = sum(item['qty'] * item['price'] for item in items)
    vat_amount = round(total_before_vat * 0.13, 2)
    total_after_vat = total_before_vat + vat_amount

    filename = f"{bill_type.lower()}_invoice_{party_name.replace(' ', '_')}_{invoice_number}.txt"

    with open(filename, "w") as f:
        f.write("*" * 80 + "\n\n")
        f.write(f"{'Skin Care Product ' + bill_type.capitalize() + ' Invoice':^80}\n\n")
        f.write(f"BILL AUTHORIZED BY\nSalesperson    : {staff_name}\nPayment Mode   : {payment_mode}\t\t\tDate : {date_today}\n\n")
        f.write("-" * 80 + "\n\n")

        f.write(f"BILL TO\nCustomer Name : {party_name}\nAddress       : {address}\t\tInvoice Number : {invoice_number}\n")
        f.write(f"Telephone No. : {contact}\nEmail         : {email}\n")
        f.write("=" * 80 + "\n")
        f.write(f"{'ID':<5}{'Brand':<20}{'Product':<20}{'Qty':<6}{'Price':<10}{'Total'}\n")
        f.write("=" * 80 + "\n")

        for idx, item in enumerate(items, 1):
            total = item['qty'] * item['price']
            f.write(f"{idx:<5}{item['brand']:<20}{item['name'].title():<20}{item['qty']:<6}${item['price']:<9.2f}{total:.2f}\n")

        f.write("-" * 80 + "\n")
        f.write(f"{'':>55}Total Before VAT : {total_before_vat:.2f}\n")
        f.write(f"{'':>55}VAT Amount      : {vat_amount:.2f}\n")
        f.write(f"{'':>55}{'-' * 25}\n")
        f.write(f"{'':>55}Grand Total     : {total_after_vat:.2f}\n")
        f.write(f"{'':>55}{'-' * 25}\n\n")

        f.write(f"{'© Copyright By WeCare Pvt Ltd':^80}\n")
        f.write("*" * 80 + "\n")

    print("\n" + "=" * 80)
    print(f"{'Skin Care Product ' + bill_type.capitalize() + ' Invoice':^80}")
    print("=" * 80)
    print(f"Customer: {party_name} | Address: {address} | Invoice #: {invoice_number}")
    print(f"{'ID':<5}{'Brand':<20}{'Product':<20}{'Qty':<6}{'Price':<10}{'Total'}")
    for idx, item in enumerate(items, 1):
        total = item['qty'] * item['price']
        print(f"{idx:<5}{item['brand']:<20}{item['name'].title():<20}{item['qty']:<6}${item['price']:<9.2f}{total:.2f}")
    print("-" * 80)
    print(f"{'':>55}Total Before VAT : {total_before_vat:.2f}")
    print(f"{'':>55}VAT Amount      : {vat_amount:.2f}")
    print(f"{'':>55}Grand Total     : {total_after_vat:.2f}")
    print("=" * 80)
    print(f"Invoice saved to file: {filename}")
