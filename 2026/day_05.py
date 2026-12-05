with open("input.txt", "r") as file:
    operations = file.readline().replace("[", "").replace("]", "").split()

def append_number(prev: int, new: int): return (prev * 10) + new

def replace_number(prev, replace_from, replace_with): return int(str(prev).replace(replace_from, replace_with))

def multiply(prev, multiplier): return prev*multiplier

def divide(prev, divider): return prev // divider

def octal(prev): return int(oct(prev)[2:])

def bksp(prev): return int(prev//10)

def compute(prev: int, op: str):
    if op == "bksp": return bksp(prev)
    elif "oct" in op: return octal(prev)
    elif "*" in op: return multiply(prev, int(op.split("*")[1]))
    elif "/" in op: return divide(prev, int(op.split("/")[1]))
    elif "-" in op: return replace_number(prev, op[0], op[-1])
    else: return append_number(prev, int(op))

# Initial strategy: increasing N, store all different values you can achieve by N operations
# hopefully making the solution computable even with larger N

NUM_LIMIT = 10000
N_LIMIT = 20
N_SILVER = 3

possible_numbers = {0: {0: True}} # Default with no actions
operation_store = {} # Storing used operations
impossible_ops = {} # Storing operations that result illegal numbers
new_nums_in_round = 0 # Keeping track of new possible numbers for each N

for num_ops in range(1, N_LIMIT):
    
    possible_numbers[num_ops] = {}
    
    new_nums_in_round = 0
    for num in possible_numbers[num_ops - 1]:
        for op in operations:

            # Check if operation leads to impossible number
            if (num, op) in impossible_ops: 
                continue

            if (num, op) not in operation_store:
                res = compute(num, op)
                if res < NUM_LIMIT:
                    new_nums_in_round += 1
                    operation_store[(num, op)] = res
                else:
                    # If new operation is illegal, flag it and continue
                    impossible_ops[(num, op)] = True
                    continue

            possible_numbers[num_ops][operation_store[(num,op)]] = True

    if new_nums_in_round == 0:
        break

# Assumption: no illegal numbers before N_SILVER
print("Silver:", sum(possible_numbers[N_SILVER]))
print("Gold:", sum(possible_numbers[len(possible_numbers)-1]))
