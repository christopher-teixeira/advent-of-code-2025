with open("2025/day1/input.txt", "r") as f:
    rotations = f.read().splitlines()
    print(rotations)

# rotations=["R8","L19","L1"]

position = 50
cnt = 0

print(f"The dial starts by pointing at {position}.")

for r in rotations:
    prev_pos = position
    clicks = int(r[1:])
    if clicks > 100:
        cnt += int(clicks / 100)
        # print(f"More than {int(clicks / 100)} full rotation.")
        clicks = clicks % 100

    if r[0] == "L":
        position -= clicks
    else:
        position += clicks

    if position < 0:
        # print("Less than 0.")
        position += 100
        if prev_pos != 0:
            cnt += 1
    elif position >= 100:
        # print("Greater than 100.")
        position -= 100
        if prev_pos != 0:
            cnt += 1
    elif position == 0:
        # print("Equals 0.")
        cnt += 1

    print(f"The dial is rotated {r} to point at {position}. Password: {cnt}")

print(cnt)