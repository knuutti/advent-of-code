with open("input.txt", "r") as file:
    data = file.read().splitlines()

acc = 2026

def parse_instruction(line, acc):
    line = line[6:].replace("acc", str(acc))
    temp = line.split(" if ")
    if len(temp) == 2:
        if not eval(temp[1]):
            return acc
    return eval(temp[0])

for line in data:
    acc = parse_instruction(line, acc) 
print("Silver", acc)
    