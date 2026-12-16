import json
from pathlib import Path
from data_source import DataSource


class JSONSource(DataSource):
    def load(self):
        with open(self.source, "r", encoding="utf-8") as file:
            return json.load(file)
    def validate(self):
        return (
            Path(self.source).is_file()
            and self.source.endswith(".json")
        )