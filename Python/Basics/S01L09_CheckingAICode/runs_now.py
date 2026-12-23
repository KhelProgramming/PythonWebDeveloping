cart = [40.0, 35.5, 24.54]

total = 0
for price in cart:
    total += price

average = total / len(cart)

if total > 100:
    total *= 0.90

total = round(total, 2)

print(f"Tota:l ${total}")
print(f"Average: ${average:.2f}")