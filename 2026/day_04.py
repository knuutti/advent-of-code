import numpy as np

def solve(data):
    instructions = 0
    for line in data:

        # Replace characters with integers 
        array = np.zeros((len(line),1))
        for i in range(len(line)): 
            array[i] = int(line[i])

        solution_flag = False
        for repeat_length in range(1,len(line)+1):
            for i in range(repeat_length):

                # Split line into sublists
                indeces = list(range(i,len(line),repeat_length))
                test_array = array[indeces].copy()
                test_array = test_array[np.where(test_array != 0)].copy()

                # Solution with STD: if all values are the same, STD = 0
                if len(test_array) == 0:
                    std = 0
                else:
                    std = np.std(test_array)
                if std > 0:
                    break

                # If we reach this block, it means all sublists have had STD = 0
                if i == repeat_length - 1:
                    instructions += repeat_length
                    solution_flag = True
                    break

            if solution_flag: break

    return instructions


if __name__ == "__main__":
    file = open("input.txt", "r")
    data = file.read()
    file.close()

    chars = [
        ("?", "0"),
        ("r", "1"),
        ("o", "2"),
        ("y", "3"),
        ("g", "4"),
        ("b", "5"),
        ("v", "6"),
    ]

    for char in chars:
        data = data.replace(char[0], char[1])

    silver_data = data.splitlines()
    gold_data = [data.replace("\n","")]

    print("Silver:", solve(silver_data))
    print("Gold:", solve(gold_data))
    
