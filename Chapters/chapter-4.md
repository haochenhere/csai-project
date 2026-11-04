## Chapter 4 : Searching and Planning

Outcome: Distinguish exploration order from a returned path and check the preconditions of a simple plan.

Vocabulary before you start. A state describes the relevant situation. A queue removes the earliest-added item first; a stack removes the latest-added item first. Recursion is a procedure calling itself on another instance. A precondition must hold before an action; an effect describes what the action changes.

Goal: separate the order of exploration from the final solution path.

### 4.1 Represent a search problem

A state describes the relevant situation. Actions lead to successor states. A goal test says whether the target has been reached. The frontier is the collection of states or partial paths still waiting to be explored.

![Directed edges: S to A and B; A to G; B to C; C to G. S is the start and G the goal.](../assets/state-search.png)

Directed graph: S to A and B; A to G; B to C; C to G.

*Figure: Directed graph: S to A and B; A to G; B to C; C to G. Original diagram.*

### 4.2 Breadth-first search uses a queue

BFS explores shallower possibilities first. Here, expand A before B when both are available, mark states when queued, and test the goal when removing a state. The returned path is S → A → G. Marking discovered states prevents repeated exploration when another route reaches the same state; on a graph with cycles, this also avoids repeatedly following the cycle.

- Remove: S; Queue afterwards: [A, B]; Meaning: Discover the two next states.
- Remove: A; Queue afterwards: [B, G]; Meaning: G is reached through A.
- Remove: B; Queue afterwards: [G, C]; Meaning: C is reached through B.
- Remove: G; Queue afterwards: Stop; Meaning: Return path S → A → G.


Exploration order is not the plan. S, A, B, G is the removal order, but S → A → B → G is not a path in this diagram. Reconstruct the solution through the recorded parent links.

Goal: connect a symbolic action description to a valid sequence of steps.
### Chapter 4.3 : Breadth-First Search (BFS)

- **Container:** a FIFO queue — the node inserted first is the one visited first.
- **Effect:** nodes are visited **in order of increasing distance from the start**, expanding one "layer" (all nodes at the same distance) before the next — like ripples spreading outward on water.
- On the example graph (A→B, A→D, A→E, B→C), BFS from A visits nodes in the order **A → B → D → E → C** (level 0: A; level 1: B, D, E; level 2: C).
- **Principal use:** finding the **shortest path (fewest steps) on unweighted graphs**, because the first time a target node is reached is necessarily via a shortest route. Its memory requirement can be large when a single level contains many nodes.

### Chapter 4.4 Depth-First Search (DFS)

- **Container:** a LIFO stack, or equivalently recursion (the call stack).
- **Effect:** the algorithm **follows a single path as deeply as possible until a dead end, then backtracks** to explore the remaining branches — like walking a maze by always going forward until blocked, then retreating to try another route.
- On the same graph, DFS from A visits nodes in the order **A → B → C → D → E** (descending A→B→C, then backtracking to visit D and E).
- **Principal use:** cycle detection, topological sort, connected components, and path-existence checks. On graphs that are deep and narrow, it typically uses less memory than BFS.

### Summary Comparison


| Aspect | BFS | DFS |
| --- | --- | --- |
| Core structure | Queue (FIFO) | Stack / recursion (LIFO) |
| Strategy | Layer by layer, near before far | Deep first, then backtrack |
| Best suited for | Shortest path on unweighted graphs | Cycle detection, topological sort, components |
| Time complexity | O(V + E) | O(V + E) — identical |
| Memory | Can be large (many nodes per level) | Often smaller on deep, narrow graphs |

### Sources (trusted, publicly available)

1. **Chapter 4.1** : https://inst.eecs.berkeley.edu/~cs188/textbook/search/state.html
2. **Chapter 4.2** : https://www.youtube.com/watch?v=pcKY4hjDrxk
3. **General Understanding of BFS and DFS** : https://www.puppygraph.com/blog/breadth-first-search
4. **Cornell University, CS2112 — "Graph traversals"**: the traversal framework, the BFS queue trace (`A B D E C`), the DFS stack trace, the O(V + E) analysis, and the note that DFS often requires less space.
5. **University of Illinois Urbana-Champaign, CS225 — "BFS & DFS"**: the "wide before deep / deep before wide" intuition, the queue- and stack-based pseudocode, and BFS's use for shortest paths.
6. **University of Washington, CSE332 / CSE373 — "Graph Traversals"**: BFS guarantees shortest paths, DFS tends to use less space, and both share the same worst-case runtime.
 

    
