input = open("input02", "r").read().strip()
pattern = "roygbv"
mod = len(pattern)
program = [pattern.index(c) for c in input]

def compute_distance(program):
    distance = 0
    current_waypoint = 0
    for waypoint in program:
        diff = waypoint - current_waypoint
        diff = mod if diff == 0 else (diff % mod)
        distance += diff
        current_waypoint = (current_waypoint + diff) % mod
    return distance

print(compute_distance(program))
p2 = sorted(program, reverse=True)
idx = p2.index(0)
p2 = p2[idx:] + p2[:idx]
print(compute_distance(p2))