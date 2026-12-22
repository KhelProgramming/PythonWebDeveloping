pairs = [("Maya", 85), ("Ravi", 72), ("Zoe", 91)]

# for i, pair in enumerate(pairs):
#     print(i, pair)
#
# for i, (name, score) in enumerate(pairs):
#     if name == "Maya":
#         score += 100
#     print(name, "scored:", score)
#
#     print(i, name, "->", score)

for items in pairs:
    for j, item in enumerate(items):
        print(j, item)

# for i in range(len(pairs)):
#     name, score = pairs[i]
#     if name == "Maya":
#         pairs[i][1] += 100
#     else:
#         print(name, "scored:", score)