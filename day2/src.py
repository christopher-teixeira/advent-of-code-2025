with open('day2/input.txt', 'r') as f:
    items = f.read().strip().split(',')
    ids = [range(int(start), int(end) + 1) for item in items for start, end in [item.split('-')]]

# print(ids)

invalid_ids = []

for id in ids:
    for i in id:
        s = str(i)
        if s[:len(s)//2] == s[len(s)//2:]:
            print(i)
            invalid_ids.append(i)

print(f"Sum of the invalid IDs: {sum(invalid_ids)}")

print("Part 2")
invalid_ids = []

for id in ids:
    for i in id:
        s = str(i)
        for length in range(1, len(s)):
            chunks = [s[i:i+length] for i in range(0, len(s), length)]
            if all(x == chunks[0] for x in chunks):
                print(i)
                invalid_ids.append(i)
                break
            

print(f"Sum of the invalid IDs: {sum(invalid_ids)}")