import csv
import json
import logging
import math


class PipelineError(Exception):
    pass


class DataValidationError(PipelineError):
    pass


def read_data(file_path):

    try:
        with open(file_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            required_columns = {
                "employee_id", "name", "department", "salary"
            }

            if not required_columns.issubset(reader.fieldnames or []):
                raise PipelineError("Required CSV columns are missing")

            rows = list(reader)

        logging.info(f"Loaded {len(rows)} records")

        return rows

    except (OSError, UnicodeDecodeError, csv.Error) as e:
        raise PipelineError(f"Unable to read CSV: {e}") from e


def validate_data(rows):

    valid_rows = []
    rejected_rows = []
    seen_ids = set()

    required_fields = [
        "employee_id",
        "name",
        "department",
        "salary"
    ]

    for row in rows:

        try:

            for field in required_fields:
                if not row.get(field) or not row[field].strip():
                    raise DataValidationError(f"{field} is missing")

            employee_id = int(row["employee_id"])
            salary = float(row["salary"])

            if employee_id <= 0:
                raise DataValidationError("Employee ID must be positive")

            if not math.isfinite(salary) or salary <= 0:
                raise DataValidationError(
                    "Salary must be a positive, finite number"
                )

            if employee_id in seen_ids:
                raise DataValidationError("Duplicate employee ID")

            row["employee_id"] = employee_id
            row["salary"] = salary

            valid_rows.append(row)
            seen_ids.add(employee_id)

            logging.info(f"Validated employee {employee_id}")

        except (DataValidationError, ValueError, TypeError) as e:

            rejected_rows.append(row)

            logging.warning(f"Rejected record {row}: {e}")

    logging.info(f"Valid records: {len(valid_rows)}")
    logging.info(f"Rejected records: {len(rejected_rows)}")

    return valid_rows, rejected_rows


def transform_data(valid_rows):

    if not valid_rows:
        logging.warning("No valid records to transform")
        return valid_rows

    salaries = [row["salary"] for row in valid_rows]

    min_salary = min(salaries)
    max_salary = max(salaries)

    for row in valid_rows:

        row["name"] = row["name"].strip().title()
        row["department"] = row["department"].strip().upper()

        if max_salary == min_salary:
            row["normalized_salary"] = 0.0

        else:
            normalized_salary = (
                (row["salary"] - min_salary)
                / (max_salary - min_salary)
            )

            row["normalized_salary"] = round(normalized_salary, 4)

    logging.info(f"Transformed {len(valid_rows)} records")

    return valid_rows


def write_clean_data(rows, file_path):

    fieldnames = [
        "employee_id",
        "name",
        "department",
        "salary",
        "normalized_salary"
    ]

    with open(file_path, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
            extrasaction="ignore"
        )

        writer.writeheader()
        writer.writerows(rows)

    logging.info(f"Clean data written to {file_path}")


def write_summary(valid_rows, rejected_rows, file_path):

    total_records = len(valid_rows) + len(rejected_rows)

    salaries = [row["salary"] for row in valid_rows]

    summary = {
        "total_records": total_records,
        "valid_records": len(valid_rows),
        "rejected_records": len(rejected_rows),

        "success_rate": round(
            len(valid_rows) / total_records * 100, 2
        ) if total_records else 0.0,

        "minimum_salary": min(salaries) if salaries else None,

        "maximum_salary": max(salaries) if salaries else None,

        "average_salary": round(
            sum(salaries) / len(salaries), 2
        ) if salaries else None
    }

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    logging.info(f"Summary report written to {file_path}")