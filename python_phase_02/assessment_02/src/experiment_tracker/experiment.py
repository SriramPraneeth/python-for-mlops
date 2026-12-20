from datetime import datetime

from typing import Union


class Experiment:
    def __init__(
        self,
        name: str,
        hyperparameters: dict[str, Union[int, float, str, bool]],
        metrics: dict[str, float],
    ) -> None:
        self.name = name
        self.hyperparameters = hyperparameters.copy()
        self.metrics = metrics.copy()
        self.timestamp = datetime.now().isoformat()

    def to_dict(self) -> dict[str, object]:
        return {
            "name": self.name,
            "hyperparameters": self.hyperparameters,
            "metrics": self.metrics,
            "timestamp": self.timestamp,
        }

    def __str__(self) -> str:
        return (
            f"Name: {self.name}\n"
            f"Hyperparameters: {self.hyperparameters}\n"
            f"Metrics: {self.metrics}\n"
            f"Timestamp: {self.timestamp}"
        )
