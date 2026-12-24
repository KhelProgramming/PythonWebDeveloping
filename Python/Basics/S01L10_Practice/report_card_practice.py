students = [
    {
        "student": "Asha",
        "score": 92
    },
    {
        "student": "Ben",
        "score": 78
    },
    {
        "student": "Chitra",
        "score": 85
    },
    {
        "student": "Dev",
        "score": 64
    },
    {
        "student": "Esha",
        "score": 47
    }
]

total = 0
highest = []
lowest = []

if students:
    highest.append(students[0])
    lowest.append(students[0])
else:
    print("No students found")

print("Student Name", "\t\t", "Score", "\t\t", "Grade")
print("----------------------------------------------")

for student in students:
    total += student["score"]

    if student["score"] > highest[0]["score"]:
        highest.clear()
        highest.append(student)
    elif student["score"] == highest[0]["score"]:
        if student["student"] != highest[0]["student"]:
            highest.append(student)

    if student["score"] < lowest[0]["score"]:
        lowest.clear()
        lowest.append(student)
    elif student["score"] == lowest[0]["score"]:
        if student["student"] != lowest[0]["student"]:
            lowest.append(student)

    if student["score"] >= 90:
        student["grade"] = 'A'
    elif student["score"] >= 80:
        student["grade"] = 'B'
    elif student["score"] >= 70:
        student["grade"] = 'C'
    elif student["score"] >= 60:
        student["grade"] = 'D'
    else:
        student["grade"] = 'F'

    print(student["student"], "\t\t\t", student["score"], "\t\t", student["grade"])
print()
print("Highest scoring student(s):")
for student in highest:
    print(student["student"])
print("Lowest scoring student(s):")
for student in lowest:
    print(student["student"])
print("Average class score:", total/len(students))


