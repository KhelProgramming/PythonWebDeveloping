carts = [
    [ 30.0, 20.0 ],
    [ 40.0, 35.5, 24.5 ],
    []
]

# this is the outer list
for cart in carts:
    if len(cart) == 0:
        continue
    # this is for the inner list
    total = 0
    for cart2 in cart:
        total += cart2
    # computation of the average per cart
    average = total / len(cart)
    if total >= 100:
        total *= 0.90
    print(f"Total: {total:.2f}")
    print(f"Average: {average:.2f}")