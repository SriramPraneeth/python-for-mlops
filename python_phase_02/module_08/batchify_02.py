def batchify(data, batch_size=2):
    if batch_size <= 0:
        raise ValueError("Batch size must be positive")
    for i in range(0, len(data), batch_size):
        yield data[i : i + batch_size]


data = [1, 2, 3, 4, 5]
for batch in batchify(data, batch_size=2):
    print(batch)
