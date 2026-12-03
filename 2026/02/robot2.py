from collections import Counter

program = Counter(open("input", "r").read().rstrip())


distance = 0  # current position

# offsets from start of seq
lookups = dict(zip("roygbv", range(6)))


def calc_move(distance, c):
    off = distance % 6
    move = lookups[c] - off
    if move <= 0:
        move += 6
    return move


while program.total() > 0:
    move = sorted(
        filter(lambda k: program[k] > 0, program.keys()),
        key=lambda c: -calc_move(distance, c),
    )[0]
    print(move)
    distance += calc_move(distance, move)
    program[move] -= 1
    print(f"{program} {distance} {move}")

print(distance)
