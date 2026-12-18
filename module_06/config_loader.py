import json

class ConfigError(Exception):
    pass
class MissingKeyError(ConfigError):
    pass

class InvalidTypeError(ConfigError):
    pass

class InvalidRangeError(ConfigError):
    pass

def load_config(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        config = json.load(file)
    expected_types = {
        "model_name": str,
        "learning_rate": float,
        "batch_size": int,
        "epochs": int
    }
    valid_ranges = {
        "learning_rate": (0.000001, 1),
        "batch_size": (1, 1024),
        "epochs": (1, 1000)
    }

    for key, expected_type in expected_types.items():
        if key not in config:
            raise MissingKeyError(f"Required key '{key}' is missing")
        if not isinstance(config[key], expected_type):
            raise InvalidTypeError(
                f"'{key}' must be of type {expected_type.__name__}"
            )

    for key, (minimum, maximum) in valid_ranges.items():
        if not minimum <= config[key] <= maximum:
            raise InvalidRangeError(
                f"'{key}' must be between {minimum} and {maximum}"
            )
    if not config["model_name"].strip():
        raise InvalidRangeError("Model name cannot be empty")
    return config
try:
    config = load_config("module_06/config.json")
    print("Configuration loaded successfully")
    print(config)

except ConfigError as e:
    print(f"{type(e).__name__}: {e}")