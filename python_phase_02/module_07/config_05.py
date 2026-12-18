class Config:

    def __init__(self, learning_rate, batch_size, epochs):
        self.learning_rate = learning_rate
        self.batch_size = batch_size
        self.epochs = epochs

    @property
    def learning_rate(self):
        return self._learning_rate

    @learning_rate.setter
    def learning_rate(self, value):
        if type(value) not in (int, float) or not 0 < value < 1:
            raise ValueError(" Learning rate must be between 0 and 1")
        self._learning_rate = value

    @property
    def batch_size(self):
        return self._batch_size

    @batch_size.setter
    def batch_size(self, value):
        if type(value) != int or value <= 0 or (value & (value - 1)) != 0:
            raise ValueError("Batch size must be a positive power of 2")

        self._batch_size = value

    @property
    def epochs(self):
        return self._epochs

    @epochs.setter
    def epochs(self, value):
        if type(value) != int or value <= 0:
            raise ValueError("Epochs must be a positive integer")

        self._epochs = value


if __name__ == "__main__":

    config = Config(0.01, 32, 100)

    print(f"Learning rate: {config.learning_rate}")
    print(f"Batch size: {config.batch_size}")
    print(f"Epochs: {config.epochs}")

    try:
        config.learning_rate = 1.5
    except ValueError as e:
        print(e)

    try:
        config.batch_size = 30
    except ValueError as e:
        print(e)

    try:
        config.epochs = -10
    except ValueError as e:
        print(e)
