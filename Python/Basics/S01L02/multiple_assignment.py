a, b, c = 1, 2, 3
print(a, b, c)

a, b = b, a # this actually swaps! because python takes the right side value first and then assign to the left
print(a, b, c)

x = y = 0
print(x, y)