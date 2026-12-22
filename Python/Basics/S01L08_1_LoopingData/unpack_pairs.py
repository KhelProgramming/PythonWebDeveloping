pairs = [("Maya", 85), ("Ravi", 72), ("Zoe", 91)]

for pair in pairs:
    print(pair)

for name, score in pairs:
    if name == "Maya":
        score += 100
    print(name, "scored:", score)

# for i in range(len(pairs)):
#     name, score = pairs[i]
#     if name == "Maya":
#         pairs[i][1] += 100
#     else:
#         print(name, "scored:", score)