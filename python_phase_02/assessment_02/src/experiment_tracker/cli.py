import argparse
import json

from .experiment import Experiment
from .experiment_store import ExperimentStore


def main() -> None:
    parser = argparse.ArgumentParser()

    parser.add_argument("command", choices=["add", "list", "compare", "best"])

    parser.add_argument("--name")
    parser.add_argument("--params")
    parser.add_argument("--metrics")
    parser.add_argument("--name1")
    parser.add_argument("--name2")
    parser.add_argument("--metric")

    args = parser.parse_args()

    try:
        store = ExperimentStore()
        if args.command == "add":
            if not args.name or not args.params or not args.metrics:
                raise ValueError("Name, params and metrics are required")
            hyperparameters = json.loads(args.params)
            metrics = json.loads(args.metrics)

            if not isinstance(hyperparameters, dict):
                raise ValueError("Hyperparameters must be a dictionary")

            if not isinstance(metrics, dict):
                raise ValueError("Metrics must be a dictionary")

            experiment = Experiment(args.name, hyperparameters, metrics)

            store.add(experiment)
            print("Experiment added successfully")

        elif args.command == "list":
            experiments = store.list_all()

            if not experiments:
                print("No experiments found")

            for experiment in experiments:
                print(experiment)
                print("--------------------")

        elif args.command == "best":
            if not args.metric:
                raise ValueError("Metric is required")

            print(store.best(args.metric))

        elif args.command == "compare":
            if not args.name1 or not args.name2:
                raise ValueError("Both experiment names are required")

            print(store.compare(args.name1, args.name2))

    except json.JSONDecodeError:
        print("Invalid JSON format")

    except ValueError as e:
        print(e)

    except OSError as e:
        print(e)
