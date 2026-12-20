from experiment_tracker.experiment import Experiment


def test_create_experiment(sample_experiment: Experiment) -> None:
    assert sample_experiment.name == "experiment_1"
    assert sample_experiment.hyperparameters["learning_rate"] == 0.01
    assert sample_experiment.hyperparameters["batch_size"] == 32
    assert sample_experiment.metrics["accuracy"] == 0.92
    assert sample_experiment.metrics["precision"] == 0.89


def test_timestamp(sample_experiment: Experiment) -> None:
    assert sample_experiment.timestamp != ""
    assert isinstance(sample_experiment.timestamp, str)


def test_to_dict(sample_experiment: Experiment) -> None:
    data = sample_experiment.to_dict()
    assert data["name"] == "experiment_1"
    assert data["hyperparameters"] == sample_experiment.hyperparameters
    assert data["metrics"] == sample_experiment.metrics
    assert data["timestamp"] == sample_experiment.timestamp


def test_str(sample_experiment: Experiment) -> None:
    result = str(sample_experiment)
    assert "experiment_1" in result
    assert "accuracy" in result
    assert "0.92" in result
    assert "learning_rate" in result
