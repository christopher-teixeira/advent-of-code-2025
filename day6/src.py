from math import prod

grid = []
operators = []
with open('day6/input.txt', 'r') as f:
    for line in f:
        line = line.split()
        if line[0].isdigit():
            grid.append([int(c) for c in line])
        else:
            operators = line

# print(grid)
# print(operators) 

numbers = list(map(list, zip(*grid)))
# print(numbers)

equations = list(zip(numbers, operators))
# print(equations)

results = []

for equation in equations:
    if equation[1] == '+':
        results.append(sum(equation[0]))
    elif equation[1] == '*':
        results.append(prod(equation[0]))

# print(results)

print(f"Part 1: {sum(results)}")