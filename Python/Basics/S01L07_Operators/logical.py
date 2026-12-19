age = 20
has_id = True
temperature = 37.8

can_enter = age > 18 and has_id
fever = temperature > 37.5 or temperature < 35
blocked = not has_id

print(can_enter)
print(fever)
print(blocked)
