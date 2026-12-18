prices: dict [str, float] = {
    "milk": 1.50,
    "eggs": 3.00,
    "bread": 2.25
}

cart: list[str] = ["milk", "eggs", "milk"]
unique: set[str] = set(cart)
dims: tuple[int, int] = (30, 30)

print(len(cart), "items,", len(unique), "different")
print("Price of milk: ", prices["milk"])
print("Price list total: ", sum(prices.values()))
print("Has cheese?", "cheese" in prices)
# or maybe you can add something like
print("Has cheese?", prices.get("cheese"))
print("Box size: ", dims[0], "x", dims[1])

stocks: dict[str, int] = {
    "milk": 10,
    "eggs": 5,
    "bread": 2
}

print(stocks)
print(stocks.get("milk"), stocks.get("eggs"), stocks.get("bread"))