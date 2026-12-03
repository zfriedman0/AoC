path_string = "roygbv"

with open("input", "r") as f:
    program_string = f.readline()

counter = 0

for i in program_string:
    while True:
        for j in path_string:
            counter += 1

        if not next(i):
            break
            