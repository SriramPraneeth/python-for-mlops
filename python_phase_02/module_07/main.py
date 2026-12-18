from csv_source import CSVSource
from json_source import JSONSource
from api_source import APISource


def main():
    sources = [
        CSVSource("module_07/employees.csv"),
        JSONSource("module_07/employees.json"),
        APISource("https://example.com/employees"),
    ]
    for source in sources:
        print("-------------------------")
        print(f"Source: {type(source).__name__}")
        if source.validate():
            print("Validation successful")
            print(source.load())
        else:
            print("Invalid data source")


if __name__ == "__main__":
    main()
