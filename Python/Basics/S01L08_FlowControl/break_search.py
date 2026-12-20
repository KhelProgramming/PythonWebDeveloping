names = ["Alice", "Bob", "Charlie", "Diana"]
target = "Charlie"

for name in names:
    print("Checking:", name)
    if target == name:
        print("Found", target, "!")
        break