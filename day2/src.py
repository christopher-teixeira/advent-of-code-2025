with open('day2/input.txt', 'r') as f:
    items = f.read().strip().split(',')
    ids = [range(int(start), int(end) + 1) for item in items for start, end in [item.split('-')]]

print(ids)

invalid_ids = []

for id in ids:
    for i in id:
        s = str(i)
        if s[:len(s)//2] == s[len(s)//2:]:
            invalid_ids.append(i)

print(f"Sum of the invalid IDs: {sum(invalid_ids)}")