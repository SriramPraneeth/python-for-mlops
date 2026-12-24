import subprocess
import shutil
import logging
from pathlib import Path

logging.basicConfig(filename="deployment.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

project_dir = Path("module_14")
output_dir = Path("output")

tar_file = Path(f"{project_dir.name}.tar.gz")
checksum_file = output_dir / f"{tar_file.name}.sha256"

try:
    if not project_dir.is_dir():
        raise FileNotFoundError("Project directory not found")
    output_dir.mkdir(exist_ok = True)
    logging.info(" Output Directory created")
    subprocess.run(["tar" , "-czf" , str(tar_file), str(project_dir)],check=True)
    logging.info("Tarball created")
    shutil.copy(tar_file, output_dir)
    logging.info("Tarball copied to output directory")
    result = subprocess.run(["shasum", "-a", "256", tar_file.name],cwd=output_dir,capture_output=True,text=True,check=True)
    logging.info("SHA256 checksum generated")
    with open(checksum_file, "w", encoding="utf-8") as file:
        file.write(result.stdout)
    logging.info("Checksum file created successfully")

except subprocess.CalledProcessError as e:
    logging.error(f"Command failed: {e}")
    print(f"Command failed: {e}")

except OSError as e:
    logging.error(f"File operation failed: {e}")
    print(f"File operation failed: {e}")

