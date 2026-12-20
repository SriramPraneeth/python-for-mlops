# ML Experiment Tracker

A Built In CLI application to store and compare ML experiments.
Experiment names, hyperparameters, metrics and timestamps are
stored in an experiments.json file.

## Setup

Run the following commands from the assessment_02 directory.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## Usage

### Add an experiment

```bash
python -m experiment_tracker add --name experiment_1 --params '{"learning_rate": 0.01, "batch_size": 32}' --metrics '{"accuracy": 0.92, "precision": 0.89}'
```

### List all experiments

```bash
python -m experiment_tracker list
```

### Compare two experiments

```bash
python -m experiment_tracker compare --name1 experiment_1 --name2 experiment_3
```

### Find the best experiment

```bash
python -m experiment_tracker best --metric accuracy
```

## Run Tests

```bash
python -m pytest -v
```

## Code Quality Checks

```bash
python -m black --check src tests
python -m ruff check src tests
python -m mypy --strict src tests
```