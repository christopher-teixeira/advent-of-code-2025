with open('day3/input.txt', 'r') as f:
    banks = f.read().splitlines()

total_joltage = []
    
for battery in banks:
    # print(battery)
    potential_batteries = [int(battery[i] + battery[j]) for i in range(len(battery)) for j in range(i + 1, len(battery))]
    # print(potential_batteries)
    total_joltage.append(max(potential_batteries))

print(f"Total output joltage: {sum(total_joltage)}")