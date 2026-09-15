from collections import deque

data = open('input', 'r').read().strip().split('\n')

lights_list, buttons_list = [], []

for line in data:
    line = line.split()
    lights_list.append(tuple(0 if l == '.' else 1 for l in line[0][1:-1]))
    buttons_list.append([tuple(map(int, b[1:-1].split(','))) for b in line[1:-1]])

def search(lights, buttons):
    start = (0,) * len(lights)
    frontier = deque([(0, start)])
    visited = set()
    while frontier:
        depth, state  = frontier.popleft()
        if state in visited:
            continue
        visited.add(state)
        for b in buttons:
            new_state = press(state, b)
            if new_state==lights:
                return depth+1
            frontier.append((depth + 1, new_state))
    return None

def press(lights, button):
    new_lights = list(lights)
    for l in button:
        new_lights[l] ^= 1
    return tuple(new_lights)

total = 0
for lights, buttons in zip(lights_list, buttons_list):
    total += search(lights, buttons)

print(total)