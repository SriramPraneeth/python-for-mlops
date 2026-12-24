import gzip
import os
import shutil
import time
from pathlib import Path

logs_dir = Path("logs")
current_time = time.time()
compressed = 0
deleted = 0
unchanged = 0
print(logs_dir)
for file in list(logs_dir.iterdir()):
    if not file.is_file():
        continue
    if not file.name.endswith((".log",".log.gz")):
        continue
    modified_time = file.stat().st_mtime
    file_age = (current_time - modified_time) / 86400
    if file_age>30:
        file.unlink()
        deleted+=1
        print(f"Deleted file {file.name}")
    elif file_age>7 and file.suffix!=".gz":
        compressed_file = Path(str(file) + ".gz")
        if compressed_file.exists():
            print(f" {compressed_file.name} already exists")
            unchanged += 1
            continue
        with open(file, "rb") as source:
            with gzip.open(compressed_file, "xb") as destination:
                shutil.copyfileobj(source, destination)
        os.utime(compressed_file, (modified_time, modified_time))
        file.unlink()
        compressed += 1
        print(f"Compressed: {file.name}")
    else:
        unchanged += 1
        print(f"Unchanged: {file.name}")

print(f"Total files processed: {compressed + deleted + unchanged}")
print(f"Files compressed: {compressed}")
print(f"Files deleted: {deleted}")
print(f"Files unchanged: {unchanged}")