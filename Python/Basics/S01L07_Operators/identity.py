# 'is' operator if it is the very equal value/object
x = [1, 2, 3]
y = x
z = [1, 2, 3]

print(x is y) # true
print(x is z) # false
print(x == z) # true
# '==' if it is similar content only but not the actual same value/object

y.append(4)
print(x)
print(z)