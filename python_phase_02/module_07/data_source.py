class DataSource:

    def __init__(self, source):
        self.source = source

    def load(self):
        raise NotImplementedError("Subclass must implement load()")

    def validate(self):
        raise NotImplementedError("Subclass must implement validate()")
