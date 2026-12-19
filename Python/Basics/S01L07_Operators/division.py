a, b = 17, 5

print(a / b) # this provides the exact division along with the decimal so 3.4
print(a // b) # this however provides the floor division (3.4 becomes 3)

print(a % b) # this provides the remainder of the floor division so 2
print(a ** 2) # this means it's power so 17^2 is 289

print(-17 // 5) # this does the floor division (so instead of -3, since its -3.4 it becomes 4)
print(divmod(a, b)) # this gives out the floor, remainder so its 3, 2