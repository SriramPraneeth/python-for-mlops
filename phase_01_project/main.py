import logging

from pipeline import (
    read_csv,
    validate_data,
    transform_data,
    write_clean_data,
    write_summary,
    PipelineError
)


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(
            "phase_01_project/pipeline.log",
            mode="w"
        ),
        logging.StreamHandler()
    ]
)


def main():

    try:
        logging.info("Data pipeline started")
        rows = read_csv("phase_01_project/raw_data.csv")

        valid_rows, rejected_rows = validate_data(rows)

        clean_rows = transform_data(valid_rows)

        write_clean_data(
            clean_rows,
            "phase_01_project/clean_data.csv"
        )

        write_summary(
            clean_rows,
            rejected_rows,
            "phase_01_project/summary.json"
        )
        logging.info("Data pipeline completed successfully")
        return 0
    except (PipelineError, OSError, csv.Error) as e:
        logging.error(f"Pipeline failed: {e}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())