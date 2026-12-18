import argparse
import csv
import json

parser = argparse.ArgumentParser()

parser.add_argument("--input")
parser.add_argument("--output")
parser.add_argument("--format", choices=["csv", "json"])
parser.add_argument("--verbose", action="store_true")

args = parser.parse_args()
data = []
with open(args.input, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    fieldNames = reader.fieldnames
    for row in reader:
        data.append(row)


if args.format == "csv":
    with open(args.output, "w", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldNames)
        writer.writeheader()
        writer.writerows(data)

if args.format == "json":

    with open(args.output, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


if args.verbose:
    print(f"Input file: {args.input}")
    print(f"Output file: {args.output}")
    print(f"Output format: {args.format}")
    print("File processing completed")
