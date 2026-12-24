import shutil
import subprocess

tools = ["python", "pip", "git", "docker"]

missing_tools = []

for tool in tools:
    if shutil.which(tool):
        result = subprocess.run([tool , "--version"],capture_output = True, text = True)
        if result.returncode == 0:
            print(f"{tool}: {result.stdout.strip()}")
        else:
            print(f"Unable to retrieve version for {tool}")
    else:
        print(f"{tool}: Missing")
        missing_tools.append(tool)

if missing_tools:
    print(f"Missing tools: {missing_tools}")
else:
    print("All required tools are available")