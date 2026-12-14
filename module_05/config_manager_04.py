import json
import sys
from pathlib import Path

config_path = Path("module_05/config.json")

defaults = {
    "host": "localhost",
    "port": 8080,
    "database": "claims_db",
    "debug": False
}

if len(sys.argv) != 3:
    sys.exit("Usage: python module_05/config_manager.py <key> <value>")

if config_path.exists():
    with open(config_path, "r", encoding="utf-8") as file:
        config = json.load(file)
else:
    config = defaults.copy()

key = sys.argv[1]
value = sys.argv[2]

try:
    value = json.loads(value)
except json.JSONDecodeError:
    pass

config[key] = value

with open("module_05/config.json", "w", encoding="utf-8") as file:
    json.dump(config, file, indent=4)