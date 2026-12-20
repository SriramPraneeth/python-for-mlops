from pathlib import Path
from unittest.mock import patch

import pytest

from experiment_tracker.cli import main
from experiment_tracker.experiment import Experiment
from experiment_tracker.experiment_store import ExperimentStore


def test_cli_add(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.chdir(tmp_path)

    arguments = [
        "experiment_tracker",
        "add",
        "--name",
        "experiment_1",
        "--params",
        '{"learning_rate": 0.01}',
        "--metrics",
        '{"accuracy": 0.92}',
    ]

    with patch("sys.argv", arguments):
        main()

    output = capsys.readouterr()

    assert "Experiment added successfully" in output.out
    assert ExperimentStore().get("experiment_1") is not None


def test_cli_list(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    sample_experiment: Experiment,
) -> None:
    monkeypatch.chdir(tmp_path)

    store = ExperimentStore()
    store.add(sample_experiment)

    with patch("sys.argv", ["experiment_tracker", "list"]):
        main()

    output = capsys.readouterr()

    assert "experiment_1" in output.out


def test_cli_empty_list(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.chdir(tmp_path)

    with patch("sys.argv", ["experiment_tracker", "list"]):
        main()

    output = capsys.readouterr()

    assert "No experiments found" in output.out


def test_cli_best(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    sample_experiment: Experiment,
    second_experiment: Experiment,
) -> None:
    monkeypatch.chdir(tmp_path)

    store = ExperimentStore()
    store.add(sample_experiment)
    store.add(second_experiment)

    arguments = [
        "experiment_tracker",
        "best",
        "--metric",
        "accuracy",
    ]

    with patch("sys.argv", arguments):
        main()

    output = capsys.readouterr()

    assert "experiment_2" in output.out


def test_cli_compare(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    sample_experiment: Experiment,
    second_experiment: Experiment,
) -> None:
    monkeypatch.chdir(tmp_path)

    store = ExperimentStore()
    store.add(sample_experiment)
    store.add(second_experiment)

    arguments = [
        "experiment_tracker",
        "compare",
        "--name1",
        "experiment_1",
        "--name2",
        "experiment_2",
    ]

    with patch("sys.argv", arguments):
        main()

    output = capsys.readouterr()

    assert "accuracy: 0.92 vs 0.95" in output.out
