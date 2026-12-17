import csv
import logging

from .config import (
    INPUT_FILE,
    OUTPUT_FILE,
    SUMMARY_FILE,
    LOG_FILE
)

from .utils import (
    read_data,
    validate_data,
    transform_data,
    write_clean_data,
    write_summary,
    PipelineError
)


def main():

    try:

        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s",
            handlers=[
                logging.FileHandler(
                    LOG_FILE,
                    mode="w",
                    encoding="utf-8"
                ),
                logging.StreamHandler()
            ]
        )

        logging.info("Data pipeline started")

        rows = read_data(INPUT_FILE)

        valid_rows, rejected_rows = validate_data(rows)

        clean_rows = transform_data(valid_rows)
        print(clean_rows)
        write_clean_data(clean_rows, OUTPUT_FILE)

        write_summary(
            clean_rows,
            rejected_rows,
            SUMMARY_FILE
        )

        logging.info("Data pipeline completed successfully")

        return 0

    except (PipelineError, OSError, csv.Error) as e:
        logging.error(f"Pipeline failed: {e}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())