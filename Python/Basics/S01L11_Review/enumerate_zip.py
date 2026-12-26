names = ["Maya", "Leo"]
marks = [90, 75]

for i, name in enumerate(names, start=1):
    print(i, name)
# 1 Maya
# 2 Leo

for name, mark in zip(names, marks):
    name = "Mark"

# Maya 90
# Leo 75