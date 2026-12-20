import json
from pathlib import Path
from typing import Optional

from .experiment import Experiment


class ExperimentStore:
    def __init__(self, file_path: str = "experiments.json") -> None:
        self.file_path = Path(file_path)
        self.experiments: list[Experiment] = []
        self.load()

    def save(self) -> None:
        data = [experiment.to_dict() for experiment in self.experiments]
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load(self) -> None:
        if not self.file_path.exists():
            return
        with open(self.file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        self.experiments = []
        for item in data:
            experiment = Experiment(
                item["name"], item["hyperparameters"], item["metrics"]
            )

            experiment.timestamp = item["timestamp"]
            self.experiments.append(experiment)

    def get(self, name: str) -> Optional[Experiment]:
        for exp in self.experiments:
            if exp.name == name:
                return exp
        return None

    def add(self, experiment: Experiment) -> None:
        if self.get(experiment.name) is not None:
            raise ValueError("same Experiment already exists")
        self.experiments.append(experiment)
        self.save()

    def list_all(self) -> list[Experiment]:
        return self.experiments.copy()

    def best(self, metric_name: str) -> Experiment:
        valid_experiments = [
            exp for exp in self.experiments if metric_name in exp.metrics
        ]
        if not valid_experiments:
            raise ValueError("No experiments found for this metric")
        return max(valid_experiments, key=lambda exp: exp.metrics[metric_name])

    def compare(self, name1: str, name2: str) -> str:
        exp1 = self.get(name1)
        exp2 = self.get(name2)

        if exp1 is None or exp2 is None:
            raise ValueError("Experiment not found")

        metrics = list(exp1.metrics.keys())

        for metric in exp2.metrics:
            if metric not in metrics:
                metrics.append(metric)

        result = f"Comparison between {name1} and {name2}\n"

        for metric in metrics:
            value1 = exp1.metrics.get(metric, "N/A")
            value2 = exp2.metrics.get(metric, "N/A")

            result += f"{metric}: {value1} vs {value2}\n"

        return result
