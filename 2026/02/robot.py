program = open("input", "r").read().rstrip()


distance = 0  # current position

# offsets from start of seq
lookups = dict(zip("roygbv", range(6)))

for c in program:
    off = distance % 6
    move = lookups[c] - off
    if move <= 0:
        move += 6
    distance += move
    print(f"{distance} {c} {move}")

print(distance)
