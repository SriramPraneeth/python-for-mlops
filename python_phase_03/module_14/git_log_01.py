import subprocess

result = subprocess.run(["git", "log", "--oneline", "-10"], capture_output = True, text =True)


lines = result.stdout.splitlines()


commits = []
if result.returncode == 0:
    lines = result.stdout.splitlines()

    for line in lines:
        hash, message = line.split(" ", 1)
        commits.append((hash, message))

    print(commits)

else:
    print(result.stderr)