class SOFTWARE:
    def __init__(self, data):
        self.lines = data
        self.size = len(data)

    def parse_instruction(self, line_index, origin_value):
        line = self.lines[line_index][6:].replace("acc", str(origin_value))
        temp = line.split(" if ")
        if len(temp) == 2:
            if not eval(temp[1]):
                return origin_value
        return eval(temp[0])

    def find_result(self, start_value):
        current = start_value
        for i in range(self.size):
            current = self.parse_instruction(i, current) 
        return current

    def get_origin_values(self, depth, result) -> list[int]:
        possible_origin_values = []

        line = self.lines[-depth][6:].split(" if ")

        # Calculate the value that gives the result
        multiplier = -1
        if "- acc" in line[0]: multiplier = 1
        origin_value = multiplier*eval(line[0].replace("acc", str(multiplier*result)))

        result_valid, origin_valid = False, True
        if len(line) > 1:
            # If outcome doesnt fill the condition, 
            # it can be result of previous line
            if not eval(line[1].replace("acc", str(result))):
                result_valid = True

            # If origin doesn't fill the condition, calculation
            # never happens so it's not a possible solution
            if not eval(line[1].replace("acc", str(origin_value))):
                origin_valid = False

        if result_valid: possible_origin_values.append(result)
        if origin_valid: possible_origin_values.append(origin_value)
        return possible_origin_values

    def find_origins_helper(self, depth, result):
        if depth > self.size:
            return [result]


        final_origins = []
        for origin in self.get_origin_values(depth, result):
            for final_origin in self.find_origins_helper(depth + 1, origin):
                final_origins.append(final_origin)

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
    print("Gold:", len((gold)))
