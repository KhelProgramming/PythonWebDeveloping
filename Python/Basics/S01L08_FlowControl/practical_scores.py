scores = [88, -5, 72, 95, -1, 60]

for score in scores:
    if score == -1:
        print("Sentinel found, stopping.")
        break
    if score < 0:
        print(f"Invalid score: {score}")
        continue
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    else:
        grade = "F"
    print(f"Score: {score}, -> Grade: {grade}")