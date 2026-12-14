from pathlib import Path

directory = Path("module_05")

report = {}
largest_file = None
largest_size = -1
for path in directory.rglob("*"):
    if path.is_file():
        extension = path.suffix.lower()
        size = path.stat().st_size
        if extension not in report:
            report[extension] = {
                "count": 0,
                "total_size": 0
            }
        report[extension]["count"] += 1
        report[extension]["total_size"] += size
        if size > largest_size:
            largest_size = size
            largest_file = path
print("File Extension Report:")

for extension, details in report.items():
    print(f"{extension}: Count = {details['count']}, Total Size = {details['total_size']} bytes")

if largest_file is not None:
    print(f"\nLargest file: {largest_file}")
    print(f"Largest file size: {largest_size} bytes")
else:
    print("No files found")