from enum import Enum

class CONDITION_TYPE(Enum):
    SMALLER = 0
    GREATER = 1

class EQUATION_TYPE(Enum):
    ADD = 0
    SUB = 1

class INSTRUCTION:
    def __init__(self, line):
        self.has_condition = False
        self.condition_type = None
        self.condition_value = None
        self.equation_type = None
        self.equation_value = None

        self.fill_values(line)

    def fill_values(self, line):
        temp = line.split(" if ")
        if len(temp) > 1:
            self.has_condition = True
            if "<" in temp[1]:
                self.condition_type = CONDITION_TYPE.SMALLER
            else:
                self.condition_type = CONDITION_TYPE.GREATER
            condition_temp = temp[1].split()
            self.condition_value = int(condition_temp[-1])
        equation_temp = temp[0][6:] # cut the "acc =" part
        equation_temp = equation_temp.split()
        if "+" in equation_temp:
            self.equation_type = EQUATION_TYPE.ADD
            self.equation_value = int(equation_temp[-1])
        else:
            self.equation_type = EQUATION_TYPE.SUB
            self.equation_value = int(equation_temp[0])


class SOFTWARE:
    def __init__(self, data):
        self.size = len(data)
        self.instructions = None
        self.history = {}

        self.get_parsed_lines(data)

    def get_parsed_lines(self, data):
        parsed_lines = []
        for line in data:
            parsed_lines.append(INSTRUCTION(line))
        self.instructions = parsed_lines

    def parse_instruction(self, index, origin_value):
        instruction = self.instructions[index]

        if instruction.has_condition:
            if instruction.condition_type == CONDITION_TYPE.GREATER:
                if origin_value <= instruction.condition_value: return origin_value
            else: 
                if origin_value >= instruction.condition_value: return origin_value

        if instruction.equation_type == EQUATION_TYPE.ADD:
            return instruction.equation_value + origin_value
        else:
            return instruction.equation_value - origin_value

    def find_result(self, start_value):
        current = start_value
        for i in range(self.size):
            current = self.parse_instruction(i, current) 
        return current

    def get_origin_values(self, depth, result) -> list[int]:
        possible_origin_values = []
        instruction = self.instructions[-depth]
        origin_value = 0

        if instruction.equation_type == EQUATION_TYPE.ADD:
            origin_value = result - instruction.equation_value
        else:
            origin_value = instruction.equation_value - result

        result_valid_origin, origin_valid_origin = False, False
        if instruction.has_condition:
            if instruction.condition_type == CONDITION_TYPE.GREATER:
                if result <= instruction.condition_value:
                    result_valid_origin = True
                if origin_value > instruction.condition_value:
                    origin_valid_origin = True
            else:
                if result >= instruction.condition_value:
                    result_valid_origin = True
                if origin_value < instruction.condition_value:
                    origin_valid_origin = True
        else:
            origin_valid_origin = True

        if result_valid_origin: possible_origin_values.append(result)
        if origin_valid_origin: possible_origin_values.append(origin_value)
        return possible_origin_values

    def find_origins_helper(self, depth, result):
        if depth > self.size:
            return [result]
        
        final_origins = []
        for origin in self.get_origin_values(depth, result):
            for final_origin in self.find_origins_helper(depth + 1, origin):
                final_origins.append(final_origin)
        self.history[(depth, result)] = final_origins
        return final_origins

    def find_origins(self, final_result):
        return self.find_origins_helper(1, final_result)

if __name__ == "__main__":
    with open("input.txt", "r") as file:
        data = file.read().splitlines()

    sw = SOFTWARE(data)
    silver = sw.find_result(2026)
    print("Silver:", silver)

    gold = sw.find_origins(2026)
    print("Gold:", len(gold))
