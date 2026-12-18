def safe_file_reader(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        return "Error: File does not exist."
    except PermissionError:
        return "Error: Permission denied."
    except UnicodeDecodeError:
        return "Error: Unable to decode the file using UTF-8."


print(safe_file_reader("module_06/sample.txt"))
print(safe_file_reader("module_06/missing.txt"))
print(safe_file_reader("module_06/restricted.txt"))
print(safe_file_reader("module_06/invalid.txt"))
