SEQ = "roygbv"

def seq_pos(x):
    if x == "r":
        return 6
    return SEQ.index(x)

def get_distance(prg: str) -> int:
    current_pos = 0
    distance = 0

    for step in prg:
        location = SEQ.index(step)

        if current_pos == location:
            tmp = 6
        else:
            tmp = (location - current_pos) % 6
        distance += tmp

        current_pos = location 

    return distance

prg = open("inputs/2026/day02.txt").read().strip()
prg_sorted = "".join(sorted(list(prg), key=seq_pos, reverse=True))


print("Result 1:", get_distance(prg))
print("Result 2:", get_distance(prg_sorted))






