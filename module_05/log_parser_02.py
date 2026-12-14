with open("module_05/input_02.log", "r", encoding= "utf-8") as file:
    with open('module_05/errors.txt',"w", encoding = "utf-8") as out:
        for line in file:
            if "ERROR" in line:
                out.write(line)
                