employees = [
    ("Rahul", "IT", 75000),
    ("Priya", "HR", 60000),
    ("Arjun", "IT", 85000),
    ("Sneha", "Finance", 90000),
    ("Vikram", "HR", 55000),
    ("Anjali", "Finance", 95000),
    ("Kiran", "IT", 70000),
    ("Rohan", "Finance", 80000),
    ("Divya", "HR", 65000),
]


def tuple_to_dict(employees):
    res = {}

    for name, dept, salary in employees:
        if dept not in res:
            res[dept] = []
        res[dept].append((name, salary))

    for employee_list in res.values():
        employee_list.sort(key=lambda item: item[1], reverse=True)

        return res


print(f" Final sorted Dictionary is --  {tuple_to_dict(employees)}")
