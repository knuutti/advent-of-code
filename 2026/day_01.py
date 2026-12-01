file = open("input.txt", "r")
data = file.read().splitlines()
data_cleaned = [0] * len(data)
id_values = {}
for i,d in enumerate(data):
    val = int(d)
    data_cleaned[i] = val
    if val not in id_values:
        id_values[val] = 1
        continue
    id_values[val] += 1

sorted_ids = sorted(id_values, key=lambda x: id_values[x], reverse=True)
most_common = sorted_ids[:3]
least_common = sorted_ids[-3:]

result_silver, result_gold = 1, 1
for i in range(3):
    result_silver *= most_common[i]
    result_gold *= least_common[i]

print("Silver:", result_silver)
print("Gold:", result_gold)