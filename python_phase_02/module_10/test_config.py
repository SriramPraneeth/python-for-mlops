from python_phase_02.module_07.config_05 import Config
import pytest


@pytest.mark.parametrize(
    "lr, batch_size, epochs",
    [
        (0.01, 32, 100),
        (0.5, 64, 10),
        (0.0001, 1, 1),
        (0.9999, 128, 50),
        (0.1, 1024, 1000),
    ],
)
def test_valid_config(lr, batch_size, epochs):
    config = Config(lr, batch_size, epochs)

    assert config.learning_rate == lr
    assert config.batch_size == batch_size
    assert config.epochs == epochs


@pytest.mark.parametrize("lr", [0, 1, -0.01, 1.5, "abc", None])
def test_invalid_learning_rate(lr):
    with pytest.raises(ValueError):
        Config(lr, 32, 100)


@pytest.mark.parametrize("batch_size", [0, -32, 3, 30, 32.5, "32", None])
def test_invalid_batch_size(batch_size):
    with pytest.raises(ValueError):
        Config(0.01, batch_size, 100)


@pytest.mark.parametrize("epochs", [0, -10, 2.5, "100", None])
def test_invalid_epochs(epochs):
    with pytest.raises(ValueError):
        Config(0.01, 32, epochs)


def test_sample_config(sample_config):
    config = Config(**sample_config)
    assert config.learning_rate == 0.01
    assert config.batch_size == 32
    assert config.epochs == 100
