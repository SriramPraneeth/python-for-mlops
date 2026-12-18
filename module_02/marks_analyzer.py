def marks_analyzer(students):
    highest_score = max(students.values())
    avg_score = sum(students.values()) / len(students)
    print(f" Average Score is {avg_score}")
    top_students = [name for name, marks in students.items() if marks == highest_score]
    average_students = [name for name, marks in students.items() if marks == avg_score]
    above_average_students = [
        name for name, marks in students.items() if marks > avg_score
    ]

    return top_students, average_students, above_average_students


students = {
    "Rahul": 85,
    "Priya": 92,
    "Arjun": 78,
    "Sneha": 95,
    "Vikram": 67,
    "Anjali": 88,
    "Kiran": 74,
    "Rohan": 82,
    "Divya": 90,
    "Amit": 69,
}
top_students, average_students, above_average_students = marks_analyzer(students)

print(f" students with highest score {top_students}")
print(f" students with avergae score {average_students}")
print(f" students with score above avergae  {above_average_students}")
