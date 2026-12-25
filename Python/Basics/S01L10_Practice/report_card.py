students = [
    {"student": "Asha", "score": 92},
    {"student": "Ben", "score": 78},
    {"student": "Chitra", "score": 85},
    {"student": "Dev", "score": 64},
    {"student": "Esha", "score": 47}
]

if not students:
    print("No students found")
else:
    print(f"{'Student Name':<16}{'Score':>8}{'Grade':>8}")
    print("-" * 32)

    for s in students:
        score = s["score"]
        if score >= 90:
            s["grade"] = "A"
        elif score >= 80:
            s["grade"] = "B"
        elif score >= 70:
            s["grade"] = "C"
        elif score >= 60:
            s["grade"] = "D"
        else:
            s["grade"] = "F"

        print(f"{s['student']:<16}{score:>8}{s['grade']:>8}")

    scores = [s["score"] for s in students]
    max_score = max(scores)
    min_score = min(scores)
    average = sum(scores) / len(scores)

    highest = [s["student"] for s in students if s["score"] == max_score]
    lowest = [s["student"] for s in students if s["score"] == min_score]

    print(f"\nHighest scoring student(s): {', '.join(highest)} ({max_score})")
    print(f"Lowest scoring student(s):  {', '.join(lowest)} ({min_score})")
    print(f"Average class score:        {average:.2f}")