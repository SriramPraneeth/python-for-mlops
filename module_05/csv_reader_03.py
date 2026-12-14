import csv

with open("module_05/employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    res= {}
    for row in reader:
        dept = row["department"]
        salary = float(row["salary"])

        if dept not in res:
            res[dept] = []
        res[dept].append(salary)
    for d, s in res.items():
        res[d]=sum(s)/len(s)

with open("module_05/salary_summary.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["department", "average_salary"]
    )

    writer.writeheader()
    for dept, sal in res.items():
        writer.writerow({
            "department": dept,
            "average_salary": f"{sal:.2f}"
        })
