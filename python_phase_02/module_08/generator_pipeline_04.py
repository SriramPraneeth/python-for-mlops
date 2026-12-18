import json


def read_lines(filepath):
    with open(filepath, "r", encoding="utf-8") as file:
        for line in file:
            yield line.strip()


def filter_errors(lines):
    for line in lines:
        if "ERROR" in line:
            yield line


def parse_json(lines):
    for line in lines:
        yield json.loads(line)


def extract_field(records, field):
    for record in records:
        yield record.get(field)


if __name__ == "__main__":
    filepath = "python_phase_02/module_08/application_04.log"
    lines = read_lines(filepath)
    errors = filter_errors(lines)
    records = parse_json(errors)
    messages = extract_field(records, "message")

    for message in messages:
        print(message)
