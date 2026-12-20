from pathlib import Path

import pytest

from experiment_tracker.experiment import Experiment
from experiment_tracker.experiment_store import ExperimentStore


@pytest.fixture
def sample_experiment() -> Experiment:
    return Experiment(
        "experiment_1",
        {"learning_rate": 0.01, "batch_size": 32},
        {"accuracy": 0.92, "precision": 0.89},
    )


@pytest.fixture
def second_experiment() -> Experiment:
    return Experiment(
        "experiment_2",
        {"learning_rate": 0.001, "batch_size": 64},
        {"accuracy": 0.95, "precision": 0.87},
    )


@pytest.fixture
def sample_store(tmp_path: Path) -> ExperimentStore:
    return ExperimentStore(str(tmp_path / "experiments.json"))
