from datetime import datetime
from typing import Dict

class Model:
    def __init__(self, name:str , version:str, metrics:Dict[str,float])-> None:
        self.name = name
        self.version = version
        self.metrics = metrics.copy()
        self.created_at = datetime.now()

    def update_metrics(self,new_metrics:Dict[str,float]) -> None:
        for key, value in new_metrics.items():
            self.metrics[key] = value
    def is_better_than(self, other_model:"Model", metric_name:str)->bool:
        if self.metrics[metric_name] > other_model.metrics[metric_name]:
            return True
        else:
            return False
    def __str__(self)->str:
        return (
            f"Model: {self.name}\n"
            f"Version: {self.version}\n"
            f"Metrics: {self.metrics}\n"
            f"Created at: {self.created_at}"
        )
    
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

print(model1)
print(model2)

print(model1.is_better_than(model2, "accuracy"))
print(model1.is_better_than(model2, "precision"))

model1.update_metrics({"accuracy": 0.97})

print(model1.is_better_than(model2, "accuracy"))