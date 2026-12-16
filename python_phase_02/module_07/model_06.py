from datetime import datetime

class Model:
    def __init__(self, name , version, metrics):
        self.name = name
        self.version = version
        self.metrics = metrics.copy()
        self.created_at = datetime.now()

    def update_metrics(self,new_metrics):
        for key, value in new_metrics.items():
            self.metrics[key] = value
    def is_better_than(self, other_model, metric_name):
        if self.metrics[metric_name] > other_model.metrics[metric_name]:
            return True
        else:
            return False
    def __str__(self):
        return (
            f"Model: {self.name}\n"
            f"Version: {self.version}\n"
            f"Metrics: {self.metrics}\n"
            f"Created at: {self.created_at}"
        )
    def __eq__(self, other):
        if not isinstance(other, Model):
            return NotImplemented

        return self.name == other.name and self.version == other.version

    def __lt__(self, other):
        if not isinstance(other, Model):
            return NotImplemented

        return self.metrics["accuracy"] < other.metrics["accuracy"]

    def __hash__(self):
        return hash((self.name, self.version))


if __name__ == "__main__":

    model1 = Model("Fraud Detection", "1.0", {"accuracy": 0.92})
    model2 = Model("Fraud Detection", "2.0", {"accuracy": 0.95})
    model3 = Model("Fraud Detection", "3.0", {"accuracy": 0.90})
    model4 = Model("Fraud Detection", "1.0", {"accuracy": 0.92})

    # Equality comparison
    print(model1 == model2)
    print(model1 == model4)

    # Less-than comparison
    print(model1 < model2)

    # Sorting
    models = [model1, model2, model3]

    for model in sorted(models):
        print(model.version, model.metrics["accuracy"])

    # Objects as dictionary keys
    deployments = {
        model1: "Production",
        model2: "Testing"
    }

    print(deployments[model4])