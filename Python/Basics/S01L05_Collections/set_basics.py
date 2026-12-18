# this is initialized with a curly braces
# this takes the unique values inside the set

numbers = {1, 2, 2, 3, 3, 3}
print(numbers)
print(len(numbers))

numbers.add(5)
print(numbers)
print(len(numbers))

numbers.add(2)
print(numbers)
print(len(numbers))

print(3 in numbers)