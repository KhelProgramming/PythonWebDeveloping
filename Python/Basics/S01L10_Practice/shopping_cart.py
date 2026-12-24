shopping_cart = [
    {
        "name": "Notebook",
        "price": 4.50,
        "quantity": 3
    },
    {
        "name": "Pen",
        "price": 1.20,
        "quantity": 5
    },
    {
        "name": "Lamp",
        "price": 2.00,
        "quantity": 1
    },
    {
        "name": "Highlights",
        "price": 4.50,
        "quantity": 0
    },
    {
        "name": "Backpack",
        "price": 32.50,
        "quantity": 2
    }
]

total = 0

print(f"{'Item':<12}{'Price':>8}{'Qty':>8}{'Total':>8}")
print("-----------------------------------------------------")

for item in shopping_cart:
    item["total"] = (item["price"] * item["quantity"])

    if item["quantity"] >= 3:
        item["total"] -= (item["total"] * 0.10)
        percent_off = '10% off'
    else:
        percent_off = ''
    print(f"{item["name"]:<12}${item["price"]:>8.2f}{item["quantity"]:>5}${item["total"]:>8.2f}{percent_off:>9}")
    total += item["total"]

tax = total * 0.08
grand_total = total + tax

print("-----------------------------------------------------")
print(f"{'Subtotal:':<28}${total:>7.2f}")
print(f"{'Tax:':<28}${tax:>7.2f}")
print(f"{'Grand total:':<28}${grand_total:>7.2f}")
