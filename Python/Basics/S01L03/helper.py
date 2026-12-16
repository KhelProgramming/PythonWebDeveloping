tax_rate = .05

def add_tax(price):
    return price * (1 + tax_rate)

def final_price(price):
    return round(add_tax(price), 2)