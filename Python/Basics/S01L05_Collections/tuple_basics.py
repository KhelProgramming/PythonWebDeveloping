# you need to use a parenthesis to initialize a tuple.
# the difference to a list is a tuple is like a constant list, the values cannot be changed.
point = (3, 4)
single = (7, )

print(point)
print(point[0], point[1])
print(len(point), type(single))

x, y = point
print(x)
print(y)

days = ("Mon", "Tue", "Wed")
print(days[-1])