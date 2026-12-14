import csv

def csv_to_markdown(file_path):
    with open(file_path, "r", newline="", encoding="utf-8") as file:
        rows = list(csv.reader(file))
    if not rows:
        return ""
    widths = [max(3, max(map(len, column))) for column in zip(*rows)]
    result = []
    for index, row in enumerate(rows):
        formatted_row = [
            value.ljust(width) for value, width in zip(row, widths)
        ]
        result.append("| " + " | ".join(formatted_row) + " |")
        if index == 0:
            separator = ["-" * width for width in widths]
            result.append("| " + " | ".join(separator) + " |")
    return "\n".join(result)


print(csv_to_markdown("module_05/employees.csv"))