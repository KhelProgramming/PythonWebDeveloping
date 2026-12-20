age = 70
is_member = True
price = 100.0
print(f"Original Price: ${price}")

if age >= 65 or age <= 12:
    price *= 0.70
    print(f"Age discount applied: 30% off: ${price}")

if is_member:
    price *= 0.90
    print(f"Member discount applied: 90% off: ${price}")

print(f"Final price: ${price}")