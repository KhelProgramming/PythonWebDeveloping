students = [
    {
        "name": "Maya",
        "score": 85
    },
    {
        "name": "Ravi",
        "score": 72
    },
    {
        "name": "Zoe",
        "score": 91
    }
]

total = 0
passed = []

for student in students:
    total += student["score"]
    if student["score"] >= 75:
        passed.append(student["name"])

print("Total:", total)
print("Average:", total/len(students))
print("Passed:", passed)