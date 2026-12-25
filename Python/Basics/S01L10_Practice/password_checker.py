passwords = 'Crazy869!'
score = 0

if len(passwords) == 0:
    print("Password cannot be empty")

if len(passwords) < 8:
    print("Password must be at least 8 characters")
else:
    score += 1

uppercase = 0
lowercase = 0
has_digit = False
has_special = False
for password in passwords:
    if password.isupper():
        uppercase += 1
    if password.islower():
        lowercase += 1
    if password.isdigit():
        has_digit = True
    if not password.isalnum() and not password.isspace():
        has_special = True

if uppercase < 1:
    print("Password must at least have one uppercase letter")
else:
    score += 1

if lowercase < 1:
    print("Password must at least have one lowercase letter")
else:
    score += 1
if has_digit:
    score += 1
if has_special:
    score += 1

if score == 5:
    print(score, "Strong")
elif score >= 3:
    print(score, "Medium")
else:
    print(score, "Weak")
