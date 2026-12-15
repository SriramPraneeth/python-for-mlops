import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("module_06/conversion.log"),
        logging.StreamHandler()
    ]
)

data = [10, "25.5", None, "abc", 3.14, {"value": 50}, "-12", "", 0]

result = []

for value in data:

    if value is None or value =="":
        logging.warning("Value Skipped")
       
    try:
      float_value = float(value)
      result.append(float_value)
      logging.info(f" Successfully converted {value} to {float_value}")
    except (ValueError, TypeError) as e:
       logging.error(f" Failed to convert {value}: {e} ")
        

print(f"Converted values: {result}")