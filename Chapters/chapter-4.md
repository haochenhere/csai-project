## Chapter 4 : Searching and Planning

Outcome: Distinguish exploration order from a returned path and check the preconditions of a simple plan.

Vocabulary before you start. A state describes the relevant situation. A queue removes the earliest-added item first; a stack removes the latest-added item first. Recursion is a procedure calling itself on another instance. A precondition must hold before an action; an effect describes what the action changes.

Goal: separate the order of exploration from the final solution path.

### Chapter 4.1 : State Spaces and Search Problem
In order to create a rational planning agent, we need a way to mathematically express the given environment in which the agent will exist. 
To do this, we must formally express a search problem -- given our agent’s current state.

[Search Problem Diagram Source](./assets/search-problem-diagram.md)
```mermaid
flowchart TD
    SP["**Search Problem**"]:::core
    SS["State Space<br/>Set of all possible states<br/>in the world"]:::elem
    ACT["Actions<br/>Set of actions available<br/>in each state"]:::elem
    TM["Transition Model<br/>Returns the next state given<br/>a state and an action"]:::elem
    AC["Action Cost<br/>Cost incurred when moving<br/>from one state to another"]:::elem
    START["Start State<br/>State where the agent<br/>initially exists"]:::elem
    GT["Goal Test<br/>Function that takes a state<br/>and returns true if it is a goal"]:::elem
    DONE["Solution Path"]:::result

    SP --> SS
    SP --> ACT
    SP --> TM
    SP --> AC
    SP --> START
    SP --> GT

    START -->|"current state s"| ACT
    ACT -->|"pick one action a"| TM
    TM -->|"generate new state s'"| GT
    TM -->|"compute cost(s,a,s')"| AC
    GT -->|"not goal continue"| ACT
    GT -->|"goal solution found"| DONE

    classDef core fill:#dbeafe,stroke:#1e40af,color:#1e3a8a
    classDef elem fill:#f0fdf4,stroke:#15803d,color:#14532d
    classDef result fill:#fef9c3,stroke:#a16207,color:#713f12
```

### Chapter 4.2 : How Do Graph Traversals Work?

A **graph traversal** is a procedure that, beginning from a designated start node, systematically visits every node that is reachable from it, **visiting each node exactly once**. The general framework is remarkably simple: it maintains a container (the *frontier*) of nodes that remain to be processed.

```
1. Place the start node into the frontier and mark it as visited.
2. Repeat until the frontier is empty:
      Remove a node v from the frontier.
      Visit v.
      Add every unvisited neighbour of v to the frontier.
```

The single decisive design choice is the nature of this container: **using a queue (FIFO) yields BFS; using a stack (LIFO), or recursion, yields DFS.** The two algorithms are otherwise identical; they differ only in the order in which nodes are visited. *(Sources: Cornell CS2112 "Graph traversals"; Illinois CS225 "BFS & DFS".)*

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
 

    
