def calculate_result(marks):
    total = 0
    for mark in marks:
        total += mark
    
    average = total / len(marks)
    print("Average Marks:", average)
    
    if average >= 50:
        return "Pass ✅"
    else:
        return "Fail ❌"


student_marks = [45, 78, 90, 33, 60]
result = calculate_result(student_marks)
print("Result:", result)
