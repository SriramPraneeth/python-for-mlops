import yaml
import subprocess
import logging


logging.basicConfig(
    filename="task_runner.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

with open("tasks.yaml", "r", encoding="utf-8") as file:
    config = yaml.safe_load(file)

tasks = config["tasks"]

print(tasks)

completed = []
ordered_tasks = []

while len(completed)<len(tasks):
    progress = False
    for task in tasks:
        if task["name"] in completed:
            continue
        ready = True
        for dependency in task["depends_on"]:
            if dependency not in completed:
                ready = False
                break
        if ready:
            ordered_tasks.append(task)
            completed.append(task["name"])
            progress = True
    if not progress:
        logging.error("Unable to resolve task dependencies")
        raise ValueError("Check for circular or missing dependencies")


for task in ordered_tasks:
    logging.info(f" Starting task : {task["name"]}")
    try:
        result = subprocess.run(task["command"], capture_output = True, text = True)
        if result.stdout:
            logging.info(result.stdout.strip())

        if result.stderr:
            logging.warning(result.stderr.strip())

        if result.returncode == 0:
            print(f"{task['name']} completed successfully")
        else:
            logging.error(f"Task failed: {task['name']}")
            print(f"{task['name']} failed")
            break

    except OSError as e:
        logging.error(f"Unable to execute {task['name']}: {e}")
        print(f"{task['name']} failed")
        break