# this is initialized with curly braces but with key and a values.

student = {"name": "Alice", "age": 21}

print(student["name"])
print(student.get("name"))

print(student["age"])
print(student.get("age"))

print(student.keys())
print(student.values())

print(student.get("grade", "not set"))

student["grade"] = "A"
student["age"] = 22

print(student.get("grade"))
print(student.get("age"))

student.pop("age")
print(student.get("age"))
print(student)

student.clear()
print(student)