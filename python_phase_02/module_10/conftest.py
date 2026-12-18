import pytest
import tempfile
from pathlib import Path

@pytest.fixture
def sample_config():
    return {
        "learning_rate": 0.01,
        "batch_size": 32,
        "epochs":100
    }


@pytest.fixture
def sample_csv_file(tmp_path):
    file_path = tmp_path / "employees.csv"

    with open(file_path, "w", encoding="utf-8") as file:
        file.write("name,department,salary\n")
        file.write("Rahul,IT,50000\n")
        file.write("Priya,HR,60000\n")

    return file_path

@pytest.fixture
def temp_directory():
    with tempfile.TemporaryDirectory() as directory:
        yield Path(directory)