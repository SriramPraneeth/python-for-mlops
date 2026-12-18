from model_01 import Model, Optional
from typing import List

class Experiment:

    def __init__(self)-> None:
        self.models: List[Model] = []
    def add_model(self, model: "Model")-> None:
        self.models.append(model)
    def best_model(self, metric_name:str)->Optional[Model]:
        if not self.models:
            return None
        return max(
            self.models,
            key=lambda model: model.metrics[metric_name]
        )
    def summary(self)->str:
        return "\n\n".join(str(model) for model in self.models)

model1 = Model(
    "Fraud Detection",
    "1.0",
    {"accuracy": 0.92, "precision": 0.89}
)

model2 = Model(
    "Fraud Detection",
    "2.0",
    {"accuracy": 0.95, "precision": 0.87}
)

model3 = Model(
    "Fraud Detection",
    "3.0",
    {"accuracy": 0.97, "precision": 0.85}
)

experiment = Experiment()

experiment.add_model(model1)
experiment.add_model(model2)
experiment.add_model(model3)

print(experiment.summary())

print("Best model by accuracy:")
print(experiment.best_model("accuracy"))

print("Best model by precision:")
print(experiment.best_model("precision"))