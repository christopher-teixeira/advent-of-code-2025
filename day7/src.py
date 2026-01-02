from pprint import pprint

manifold = []

with open("day7/input.txt") as f:
    for line in f:
        manifold.append(list(line.strip()))

# pprint(manifold)

index = manifold[0].index("S")

# print(f"Beams enter at: {index}")
manifold[1][index] = "|"
total_splits = 0

for i in range(1, len(manifold)):
    # print("***************************************")
    splits = [n for n, char in enumerate(manifold[i]) if char == "^" and manifold[i-1][n] == "|"]
    # print(f"Beams split at: {splits}")
    beams = [i for i, char in enumerate(manifold[i-1]) if char == "|"]

    for s in splits:
        manifold[i][s-1] = "|"
        manifold[i][s+1] = "|"
        total_splits += 1

    for b in beams:
        if manifold[i][b] == ".":
            manifold[i][b] = "|"

    # pprint(manifold)

# print("***************************************")
beams = [i for i, char in enumerate(manifold[-2]) if char == "|"]
for b in beams:
    if manifold[-1][b] == ".":
        manifold[-1][b] = "|"

# pprint(manifold)
print(f"Total splits: {total_splits}")