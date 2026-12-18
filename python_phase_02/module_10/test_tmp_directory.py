def test_write_file(temp_directory):

    file_path = temp_directory / "sample.txt"

    with open(file_path, "w", encoding="utf-8") as file:
        file.write("Hello MLOps")

    assert file_path.exists()

    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()

    assert content == "Hello MLOps"
