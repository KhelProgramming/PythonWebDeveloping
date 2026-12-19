name = ""

print(name or "Guest") # "Guest"
print("Alice" or "Guest") # "Alice"
print(0 and 5) # 0 since its 0 is already considered false, we dont need to check the other value to prove its True so it returns 0
print(3 and 5) # 5 since 3 is considered True, we have to check if the 5 is also True and since it is, it returns 5