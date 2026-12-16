from pipeline_04 import Pipeline
from step_classes_04 import CleanStep, TransformStep, ValidateStep


def main():

    data = [" 50000 ", "75000", "", " -1000 ", "90000"]
    steps = [
        CleanStep(),
        TransformStep(),
        ValidateStep()
    ]
    pipeline = Pipeline(steps)
    print(f"Original data: {data}")
    result = pipeline.run(data)
    print(f"Final result: {result}")


if __name__ == "__main__":
    main()