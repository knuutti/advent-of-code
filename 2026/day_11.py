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

    # Returns list of possible values that return the given result
    # by using this instruction
    def get_origin_values(self, result):
        origin_values = []
        if self.equation_type == EQUATION_TYPE.ADD:
            origin_value = result - self.equation_value
        else:
            origin_value = self.equation_value - result

        result_valid_origin, origin_valid_origin = False, False
        if self.has_condition:
            if self.condition_type == CONDITION_TYPE.GREATER:
                if result <= self.condition_value:
                    result_valid_origin = True
                if origin_value > self.condition_value:
                    origin_valid_origin = True
            else:
                if result >= self.condition_value:
                    result_valid_origin = True
                if origin_value < self.condition_value:
                    origin_valid_origin = True
        else:
            origin_valid_origin = True

        if not origin_valid_origin: origin_value = None
        return origin_value, result_valid_origin

    # Return value of accumulator after the instruction
    def get_result(self, value):
        if self.has_condition:
            if self.condition_type == CONDITION_TYPE.GREATER:
                if value <= self.condition_value: return value
            else: 
                if value >= self.condition_value: return value

        if self.equation_type == EQUATION_TYPE.ADD:
            return self.equation_value + value
        else:
            return self.equation_value - value


class SOFTWARE:
    def __init__(self, data):
        self.size = len(data)
        self.instructions = None
        self.origins = {}
        self.get_parsed_lines(data)

    def get_parsed_lines(self, data):
        parsed_lines = []
        for line in data:
            parsed_lines.append(INSTRUCTION(line))
        self.instructions = parsed_lines

    def parse_instruction(self, index, value):
        instruction = self.instructions[index]
        return instruction.get_result(value)
        

    def find_result(self, start_value):
        current = start_value
        for i in range(self.size):
            current = self.parse_instruction(i, current) 
        return current

    def get_origin_values(self, depth, result) -> list[int]:
        instruction = self.instructions[-depth]
        return instruction.get_origin_values(result)

    def find_origins_helper(self, depth, result):
        if depth > self.size:
            if result not in self.origins:
                self.origins[result] = True
            return []
        
        final_origins = {}
        origin, result_is_valid_origin = self.get_origin_values(depth, result)
        if origin:
            for final_origin in self.find_origins_helper(depth + 1, origin):
                final_origins[final_origin] = True
        if result_is_valid_origin:
            for final_origin in self.find_origins_helper(depth + 1, result):
                final_origins[final_origin] = True
        return final_origins

    def find_origins(self, final_result):
        self.find_origins_helper(1, final_result)
        return len(self.origins)

if __name__ == "__main__":
    with open("input.txt", "r") as file:
        data = file.read().splitlines()

    sw = SOFTWARE(data)
    print("Silver:", sw.find_result(2026))
    print("Gold:", sw.find_origins(2026))
