from itertools import groupby

data = [
    ("2026-01-05", 0.85),
    ("2026-02-10", 0.90),
    ("2026-01-15", 0.90),
    ("2026-03-05", 0.93),
    ("2026-02-20", 0.94),
    ("2026-01-25", 0.95),
    ("2026-03-15", 0.97)
]
sorted_data = sorted(data, key=lambda item: item[0])
monthly_groups = groupby(
    sorted_data,
    key=lambda item: item[0][:7]
)
monthly_averages = {
    month: round(sum(values) / len(values), 2)
    for month, group in monthly_groups
    for values in [[value for date, value in group]]
}
print(monthly_averages)