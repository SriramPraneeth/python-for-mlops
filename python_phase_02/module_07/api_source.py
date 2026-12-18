from data_source import DataSource


class APISource(DataSource):
    def load(self):
        return [
            {"id": 4, "name": "Sneha", "department": "Finance"},
            {"id": 5, "name": "Vikram", "department": "HR"},
        ]

    def validate(self):
        return self.source.startswith(("http://", "https://"))
