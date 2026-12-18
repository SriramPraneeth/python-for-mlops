class PipelineError(Exception):
    pass


class DataValidationError(PipelineError):
    pass


class TransformationError(PipelineError):
    pass


class LoadError(PipelineError):
    pass


def run_pipeline(valid_data, transform_success, load_success):
    if not valid_data:
        raise DataValidationError("Data validation failed")
    if not transform_success:
        raise TransformationError("Data transformation failed")
    if not load_success:
        raise LoadError("Data loading failed")
    return "Pipeline completed successfully"


test_cases = [
    (True, True, True),
    (False, True, True),
    (True, False, True),
    (True, True, False),
]

for case in test_cases:
    try:
        print(run_pipeline(*case))

    except PipelineError as e:
        print(f"{type(e).__name__}: {e}")
