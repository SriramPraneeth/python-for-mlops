class SlidingWindow:
    def __init__(self, data, window_size):
        if type(window_size) != int or window_size <= 0:
            raise ValueError("Window size must be a positive integer")
        self.data = data
        self.window_size = window_size
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index + self.window_size > len(self.data):
            raise StopIteration
        window = self.data[self.index : self.index + self.window_size]
        self.index += 1
        return window


if __name__ == "__main__":
    data = [1, 2, 3, 4, 5]
    windows = SlidingWindow(data, 3)
    for window in windows:
        print(window)
