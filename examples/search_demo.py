"""Guide section 2.4: breadth-first and depth-first search, step by step. Python 3, no packages.

    python3 examples/search_demo.py        breadth-first search (A before B)
    python3 examples/search_demo.py dfs    depth-first search (B first)

Try editing GRAPH (for example add "B": ["C", "G"]) and predict the result before running.
"""
import sys
from collections import deque

GRAPH = {"S": ["A", "B"], "A": ["G"], "B": ["C"], "C": ["G"], "G": []}   # directed edges
START, GOAL = "S", "G"


def path_to(goal, parent):
    path = [goal]
    while parent[path[-1]] is not None:
        path.append(parent[path[-1]])
    return " -> ".join(reversed(path))


def bfs():
    frontier = deque([START]); parent = {START: None}; removed = []
    print("BFS: queue = first in, first out. States are marked when added.")
    while frontier:
        state = frontier.popleft(); removed.append(state)
        if state == GOAL:
            print(f"Remove {state}: goal reached.")
            return removed, path_to(GOAL, parent)
        for nxt in GRAPH[state]:
            if nxt not in parent:
                parent[nxt] = state; frontier.append(nxt)
        print(f"Remove {state}: frontier is now {list(frontier)}")
    return removed, None


def dfs():
    frontier = [START]; parent = {START: None}; removed = []
    print("DFS: stack = last in, first out. B is pushed last, so it is explored first.")
    while frontier:
        state = frontier.pop(); removed.append(state)
        if state == GOAL:
            print(f"Remove {state}: goal reached.")
            return removed, path_to(GOAL, parent)
        for nxt in GRAPH[state]:
            if nxt not in parent:
                parent[nxt] = state; frontier.append(nxt)
        print(f"Remove {state}: frontier is now {frontier}")
    return removed, None


if __name__ == "__main__":
    removed, path = dfs() if sys.argv[1:] == ["dfs"] else bfs()
    print("Removal order:", ", ".join(removed))
    print("Path found:   ", path or "none")
