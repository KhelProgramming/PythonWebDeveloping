name: str = "Alice"
age: int = 21
price: float = 2.50
fruits: list[str] = ["apple", "banana"]
point: tuple[int, int] = (1, 2)
tags: set[str] = {"new", "old"}
scores: dict[str, int] = {"math": 90, "art": 75}

print(name, age, price)
print(fruits, point, tags)
print(scores)

print(type(name), type(age), type(price), type(fruits), type(point), type(tags), type(scores))