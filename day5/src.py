with open('day5/input.txt', 'r') as f:
    parts = f.read().split('\n\n')
    ranges = parts[0].splitlines()
    ingredients = parts[1].splitlines() if len(parts) > 1 else []

# print(ranges)
# print(ingredients)

# fresh_ingredients = set(x for x in range(start, end+1) for start,end in r for r in ranges.split('-'))
# fresh_IDs = {x for r in ranges for start, end in [r.split('-')] for x in range(int(start), int(end) + 1)}
# print(fresh_IDs)

# fresh_ingredients = [i for i in ingredients if int(i) in fresh_IDs]
# print(fresh_ingredients)

fresh_IDs = [range(int(x[0]), int(x[1]) + 1) for x in [r.split('-') for r in ranges]]
# print(ranges)

fresh_ingredients = set([i for r in fresh_IDs for i in ingredients if int(i) in r])
# print(fresh_ingredients)

print(f"Part 1: {len(fresh_ingredients)} fresh ingredients")

sorted_ranges = sorted(fresh_IDs, key=lambda x: x[0] if isinstance(x, tuple) else x.start)
# print(sorted_ranges)

first = sorted_ranges[0]
merged = [[first.start, first.stop]]

for current in sorted_ranges[1:]:
    curr_start = current.start
    curr_stop = current.stop
    
    last_merged_start, last_merged_stop = merged[-1]

    if curr_start <= last_merged_stop:
        merged[-1][1] = max(last_merged_stop, curr_stop)
    else:
        merged.append([curr_start, curr_stop])

fresh_ingredients_IDs = [range(r[0], r[1]) for r in merged]
# print(fresh_ingredients_IDs)

total = sum([len(r) for r in fresh_ingredients_IDs])

print(f"Part 2: {total} fresh ingredients")

