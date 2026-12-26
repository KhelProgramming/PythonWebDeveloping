scores = {"Maya": 90, "Leo": 75}

for item in scores:
    print(item)
# {"Maya": 90}, {"Leo": 75} - this is incorrect
# Maya
# Leo - it must give keys

for name, score in scores.items():
    print(name, score)
# Maya 90
# Leo 75