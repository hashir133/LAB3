
# ==========================================
# Water Jug Problem using DFS
# Prints rules applied at each step
# ==========================================

from collections import deque

# Jug capacities
JUG1_CAP = 4
JUG2_CAP = 3

# Target
TARGET = 2


# ---------- DFS FUNCTION ----------
def dfs():
    stack = [(0, 0, [])]   # (state, path)
    visited = set()

    while stack:
        (a, b, path) = stack.pop()

        if (a, b) in visited:
            continue

        visited.add((a, b))
        path = path + [(a, b)]

        # Goal check
        if a == TARGET or b == TARGET:
            return path

        # ---------- Possible Moves ----------
        next_states = []

        # Fill Jug1
        next_states.append(((JUG1_CAP, b), "Fill Jug1"))

        # Fill Jug2
        next_states.append(((a, JUG2_CAP), "Fill Jug2"))

        # Empty Jug1
        next_states.append(((0, b), "Empty Jug1"))

        # Empty Jug2
        next_states.append(((a, 0), "Empty Jug2"))

        # Pour Jug1 → Jug2
        pour = min(a, JUG2_CAP - b)
        next_states.append(((a - pour, b + pour), "Pour Jug1 → Jug2"))

        # Pour Jug2 → Jug1
        pour = min(b, JUG1_CAP - a)
        next_states.append(((a + pour, b - pour), "Pour Jug2 → Jug1"))

        # Add to stack
        for state, action in next_states:
            if state not in visited:
                stack.append((state, path + [action]))

    return None


# ---------- RUN ----------
result = dfs()

print("\n====== WATER JUG SOLUTION USING DFS ======\n")

if result:
    step = 1
    for item in result:
        if isinstance(item, tuple):
            print(f"State {step}: Jug1={item[0]}L , Jug2={item[1]}L")
            step += 1
        else:
            print("  Rule:", item)
else:
    print("No solution found.") 


print("\nGoal: Get exactly", TARGET, "liters in any jug.")
