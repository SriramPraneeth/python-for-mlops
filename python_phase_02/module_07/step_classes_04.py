class CleanStep:

    def run(self, data):
        return [val.strip() for val in data if val.strip()]


class TransformStep:

    def run(self, data):
        return [float(val) for val in data]


class ValidateStep:

    def run(self, data):
        return [val for val in data if val > 0]
