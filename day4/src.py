with open('day4/input.txt', 'r') as f:
    grid = [list(line.strip()) for line in f if line.strip()]

# print(grid)

rows, cols = len(grid), len(grid[0])
matches = [(r, c) for r in range(rows) for c in range(cols)
           if grid[r][c] == '@' and
           [grid[r+dr][c+dc] for dr in range(-1, 2) for dc in range(-1, 2)
            if (dr or dc) and 0 <= r+dr < rows and 0 <= c+dc < cols].count('@') < 4]

# print(matches)

print(f"Part 1: {len(matches)}")

total = 0
while True:
    matches = [(r, c) for r in range(rows) for c in range(cols)
           if grid[r][c] == '@' and
           [grid[r+dr][c+dc] for dr in range(-1, 2) for dc in range(-1, 2)
            if (dr or dc) and 0 <= r+dr < rows and 0 <= c+dc < cols].count('@') < 4]

    total += len(matches)

    if not matches:
        break
    for r, c in matches:
        grid[r][c] = 'x'

    # print(f"Remove {len(matches)} roll of paper:")
    # print(grid)

print(f"Part 2: {total}")
