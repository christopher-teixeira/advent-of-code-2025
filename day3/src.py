with open('day3/input.txt', 'r') as f:
    banks = f.read().splitlines()

total_joltage = []
    
for battery in banks:
    # print(battery)
    potential_batteries = [int(battery[i] + battery[j]) for i in range(len(battery)) for j in range(i + 1, len(battery))]
    # print(potential_batteries)
    total_joltage.append(max(potential_batteries))

print(f"Total output joltage: {sum(total_joltage)}")

print("Part 2")

total_joltage = 0
num_digits_to_find = 12

for battery in banks:
    result_num_str = ""
    start_index = 0
    
    for i in range(num_digits_to_find):
        end_index = len(battery) - (num_digits_to_find - 1 - i)
        
        max_digit = '0'
        max_digit_index = start_index
        for j in range(start_index, end_index):
            if battery[j] > max_digit:
                max_digit = battery[j]
                max_digit_index = j
        
        result_num_str += max_digit
        start_index = max_digit_index + 1
        
    total_joltage += int(result_num_str)

print(f"Total output joltage: {total_joltage}")
