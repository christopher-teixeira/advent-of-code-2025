from math import prod

grid = []
lines = []

with open('day6/input.txt', 'r') as f:
    for line in f:
        # print(line[:10])
        if line.split()[0].strip().isdigit():
            lines.append(line)
        else:
            operator_string = line

# print(f"Length of Lines: {len(lines)}")

indices = [index for index, s in enumerate(operator_string) if not s.isspace()]
operators = [s for s in operator_string if not s.isspace()]

# print(f"Indexes of non-space characters: {indices}")
# print(f"Operators: {operators}")

for l in lines: 
    g = []
    # print(l[0:3])
    for i in range(len(indices)-1):
        # print(f"{i}: {indices[i]}:{indices[i+1]-1}")
        g.append(l[indices[i]:indices[i+1]-1])

    g.append(l[indices[-1]:])
    grid.append(g)

# print("Grid:")
# print(grid[:4])

numbers = list(map(list, zip(*grid)))
# print("Numbers:")
# print(numbers[:4])
# print(numbers[-4:])

equations = list(zip(numbers, operators))
# print("Equations:")
# print(equations[:4])

results = []

for equation in equations:
    o = equation[1].strip() 
    e = [e.strip() for e in equation[0]]
    # print(e)
    if o == '+':
        results.append(sum(map(int, e)))
    elif o == '*':
        results.append(prod(map(int, e)))

# print("Results:")
# print(results[:4])

print(f"Part 1: {sum(results)}")

transposed_numbers = [["".join(n) for n in zip(*p)] for p in numbers]
numbers = [[s for s in row if s.strip().isdigit()] for row in transposed_numbers]
# print("Transposed Numbers:")
# print(transposed_numbers[:4])
# print("Numbers:")
# print(numbers[:4])
equations = list(zip(numbers, operators))
# print(equations[:4])
results = []

for equation in equations:
    o = equation[1].strip() 
    e = [e.strip() for e in equation[0]]
#     # print(e)
    if o == '+':
        results.append(sum(map(int, e)))
    elif o == '*':
        results.append(prod(map(int, e)))

print(f"Part 2: {sum(results)}")