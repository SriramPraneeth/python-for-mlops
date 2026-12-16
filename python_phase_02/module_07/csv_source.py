from data_source import DataSource
import csv
from pathlib import Path
class CSVSource(DataSource):
    def load(self):
        with open(self.source, "r", newline="", encoding= "utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)

    def validate(self):
        return(
            Path(self.source).is_file() and self.source.endswith(".csv")
        )