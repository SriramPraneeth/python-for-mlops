import json
import yaml
import sys
from pathlib import Path

if len(sys.argv) != 3:
    sys.exit("Usage: python converter.py <input_file> <output_file>")
input_path = Path(sys.argv[1])
output_path = Path(sys.argv[2])
if not input_path.exists():
    sys.exit("Input file does not exist")

input_extension = input_path.suffix.lower()
output_extension = output_path.suffix.lower()

with open(input_path, "r", encoding="utf-8") as file:

    if input_extension == ".json":
        data = json.load(file)

    elif input_extension in (".yaml", ".yml"):
        data = yaml.safe_load(file)

    else:
        sys.exit("Unsupported input file format")

if output_extension not in (".json", ".yaml", ".yml"):
    sys.exit("Unsupported output file format")

with open(output_path, "w", encoding="utf-8") as file:

    if output_extension == ".json":
        json.dump(data, file, indent=4)

    elif output_extension in (".yaml", ".yml"):
        yaml.safe_dump(data, file, sort_keys=False)

print(f"Successfully converted {input_path} to {output_path}")