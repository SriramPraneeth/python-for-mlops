for n in range(1, 101):
    if n % 3 == 0 and n % 5 == 0:
        print("MLOpsPipeline")
    elif n % 3 == 0:
        print("MLOps")
    elif n % 5 == 0:
        print("Pipeline")
    else:
        print(n)
