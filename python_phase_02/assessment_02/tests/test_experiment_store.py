import json
from pathlib import Path

import pytest

from experiment_tracker.experiment import Experiment
from experiment_tracker.experiment_store import ExperimentStore


def test_empty_store(sample_store: ExperimentStore) -> None:
    assert sample_store.list_all() == []


def test_add_experiment(
    sample_store: ExperimentStore,
    sample_experiment: Experiment,
) -> None:
    sample_store.add(sample_experiment)
    assert len(sample_store.list_all()) == 1


def test_duplicate_experiment(
    sample_store: ExperimentStore,
    sample_experiment: Experiment,
) -> None:
    sample_store.add(sample_experiment)
    with pytest.raises(ValueError):
        sample_store.add(sample_experiment)


def test_get_experiment(
    sample_store: ExperimentStore,
    sample_experiment: Experiment,
) -> None:
    sample_store.add(sample_experiment)
    result = sample_store.get("experiment_1")
    assert result == sample_experiment


def test_get_missing_experiment(sample_store: ExperimentStore) -> None:
    result = sample_store.get("unknown")
    assert result is None


def test_list_all(
    sample_store: ExperimentStore,
    sample_experiment: Experiment,
    second_experiment: Experiment,
) -> None:
    sample_store.add(sample_experiment)
    sample_store.add(second_experiment)
    result = sample_store.list_all()
    assert len(result) == 2
    assert result[0].name == "experiment_1"
    assert result[1].name == "experiment_2"


def test_save(
    sample_store: ExperimentStore,
    sample_experiment: Experiment,
) -> None:
    sample_store.add(sample_experiment)
    assert sample_store.file_path.exists()
    with open(sample_store.file_path, "r", encoding="utf-8") as file:
        data = json.load(file)
    assert data[0]["name"] == "experiment_1"
    assert data[0]["metrics"]["accuracy"] == 0.92


def test_load(
    sample_store: ExperimentStore,
    sample_experiment: Experiment,
) -> None:
    sample_store.add(sample_experiment)
    new_store = ExperimentStore(str(sample_store.file_path))
    result = new_store.get("experiment_1")
    assert result is not None
    assert result.name == "experiment_1"
    assert result.timestamp == sample_experiment.timestamp
    assert result.metrics == sample_experiment.metrics


def test_best_accuracy(
    sample_store: ExperimentStore,
    sample_experiment: Experiment,
    second_experiment: Experiment,
) -> None:
    sample_store.add(sample_experiment)
    sample_store.add(second_experiment)

    result = sample_store.best("accuracy")

    assert result.name == "experiment_2"


def test_best_precision(
    sample_store: ExperimentStore,
    sample_experiment: Experiment,
    second_experiment: Experiment,
) -> None:
    sample_store.add(sample_experiment)
    sample_store.add(second_experiment)

    result = sample_store.best("precision")

    assert result.name == "experiment_1"


def test_best_missing_metric(
    sample_store: ExperimentStore,
    sample_experiment: Experiment,
) -> None:
    sample_store.add(sample_experiment)

    with pytest.raises(ValueError):
        sample_store.best("recall")


def test_compare(
    sample_store: ExperimentStore,
    sample_experiment: Experiment,
    second_experiment: Experiment,
) -> None:
    sample_store.add(sample_experiment)
    sample_store.add(second_experiment)

    result = sample_store.compare("experiment_1", "experiment_2")

    assert "accuracy: 0.92 vs 0.95" in result
    assert "precision: 0.89 vs 0.87" in result


def test_compare_missing_experiment(
    sample_store: ExperimentStore,
    sample_experiment: Experiment,
) -> None:
    sample_store.add(sample_experiment)

    with pytest.raises(ValueError):
        sample_store.compare("experiment_1", "unknown")


def test_invalid_json(tmp_path: Path) -> None:
    file_path = tmp_path / "experiments.json"

    with open(file_path, "w", encoding="utf-8") as file:
        file.write("Invalid JSON")

    with pytest.raises(json.JSONDecodeError):
        ExperimentStore(str(file_path))
