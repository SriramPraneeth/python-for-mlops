from model_06 import Model
from typing import Dict, Tuple, Optional, List


class Registry:
    def __init__(self) -> None:
        self.models: Dict[Tuple[str, str], Model] = {}

    def register(self, model: "Model") -> None:
        key = (model.name, model.version)
        if key in self.models:
            raise ValueError("Model version already registered")
        self.models[key] = model
        print(f"Registered: {model.name} - {model.version}")

    def get(self, name: str, version: str) -> Optional[Model]:
        key = (name, version)
        return self.models.get(key)

    def list_all(self) -> List[Model]:
        return list(self.models.values())

    def delete(self, name: str, version: str) -> None:
        key = (name, version)
        if key in self.models:
            del self.models[key]
            print(f"Deleted: {name} - {version}")
        else:
            print("Model not found")


if __name__ == "__main__":

    model1 = Model("Fraud Detection", "1.0", {"accuracy": 0.92})
    model2 = Model("Fraud Detection", "2.0", {"accuracy": 0.95})
    model3 = Model("Credit Risk", "1.0", {"accuracy": 0.89})
    registry = Registry()
    registry.register(model1)
    registry.register(model2)
    registry.register(model3)
    print("\nAll registered models:")
    for model in registry.list_all():
        print(model.name, model.version)
    print("\nRetrieve a specific model:")
    print(registry.get("Fraud Detection", "2.0"))
    print("\nDelete a model:")
    registry.delete("Fraud Detection", "1.0")
    print("\nRemaining models:")
    for model in registry.list_all():
        print(model.name, model.version)
