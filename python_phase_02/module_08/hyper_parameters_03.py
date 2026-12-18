from itertools import product

hyperparameters = {
    "lr": [0.01, 0.001],
    "batch_size": [32, 64],
    "optimizer": ["adam", "sgd"],
}
combinations = product(*hyperparameters.values())

for index, combination in enumerate(combinations, start=1):
    experiment = dict(zip(hyperparameters.keys(), combination))
    print(f"Experiment {index}: {experiment}")
