def calculate_result(marks):

    total = sum(marks)
    avg = total / len(marks)

    if avg >= 90:
        grade = "A+"
    elif avg >= 80:
        grade = "A"
    elif avg >= 70:
        grade = "B"
    elif avg >= 60:
        grade = "C"
    elif avg >= 50:
        grade = "D"
    else:
        grade = "F"

    if min(marks) < 35:
        result = "FAIL"
    else:
        result = "PASS"

    return total, avg, grade, result