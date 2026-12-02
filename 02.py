with open("inputs/02.txt") as f:
    program = f.read()

# A

map_waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

mapped_waypoints = [map_waypoints[waypoint] for waypoint in program]

start_point = 0
current_point = start_point
total_steps = 0

for mapped_waypoint in mapped_waypoints:
    mod = (mapped_waypoint - current_point) % 6
    steps = mod if mod != 0 else 6
    total_steps += steps
    current_point = mapped_waypoint

print(total_steps)

# B
waypoint_counts = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
order = [0, 5, 4, 3, 2, 1]
for mapped_waypoint in mapped_waypoints:
    waypoint_counts[mapped_waypoint] += 1

current_waypoint = 0
steps = 0

for waypoint in order:
    if waypoint == current_waypoint:
        steps += 6 * waypoint_counts[waypoint]
        continue
    steps += (waypoint - current_waypoint) % 6 + 6 * (waypoint_counts[waypoint] - 1)
    current_waypoint = waypoint
print(steps)
