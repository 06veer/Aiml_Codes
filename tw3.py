from queue import PriorityQueue

def a_star(graph, heuristics, start, goal):
    open_list = PriorityQueue()
    open_list.put((0, start))
    
    g_cost = {start: 0}
    parent = {start: None}
    closed_set = set()

    step = 1

    while not open_list.empty():
        print(f"\n--- Step {step} ---")
        step += 1

        current_f, current = open_list.get()
        print(f"Current Node: {current} (f = {current_f})")

        if current in closed_set:
            print("Already visited, skipping...")
            continue

        if current == goal:
            print("Goal reached!")
            break

        closed_set.add(current)

        print("Exploring neighbors:")
        for neighbor, cost in graph[current]:
            new_cost = g_cost[current] + cost
            print(f"  Checking {neighbor} (cost = {cost})")

            if neighbor not in g_cost or new_cost < g_cost[neighbor]:
                g_cost[neighbor] = new_cost
                f_cost = new_cost + heuristics[neighbor]
                open_list.put((f_cost, neighbor))
                parent[neighbor] = current

                print(f"    Updated: g = {new_cost}, h = {heuristics[neighbor]}, f = {f_cost}")
            else:
                print("    Not updated (higher cost)")

    if goal not in g_cost:
        return None, float('inf')

    # Reconstruct path
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]

    path.reverse()
    return path, g_cost[goal]


# Graph
graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 3), ('E', 1)],
    'C': [('F', 5)],
    'D': [('G', 2)],
    'E': [('G', 4)],
    'F': [('G', 2)],
    'G': []
}

# Heuristics
heuristics = {
    'A': 6,
    'B': 4,
    'C': 4,
    'D': 2,
    'E': 2,
    'F': 1,
    'G': 0
}

start = 'A'
goal = 'G'

path, cost = a_star(graph, heuristics, start, goal)

print("\nFinal Result:")
print("Shortest Path:", path)
print("Total Cost:", cost)