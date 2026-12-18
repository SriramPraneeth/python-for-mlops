# with open("python_phase_02/module_08/large_file.txt", "w", encoding="utf-8") as file:

#     for i in range(100000):
#         file.write(f"Record {i}: Python is used for MLOps pipelines.\n")


def read_in_chunks(filepath, chunk_size=1024):
    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")
    with open(filepath, "r", encoding="utf-8") as file:
        while True:
            chunk = file.read(chunk_size)
            if not chunk:
                break
            yield chunk


if __name__ == "__main__":

    filepath = "python_phase_02/module_08/large_file.txt"

    for index, chunk in enumerate(read_in_chunks(filepath), start=1):
        print(f"Chunk {index}: {len(chunk)} characters")
