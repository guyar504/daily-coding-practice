# Day 16: Breadth-First Search（广度优先搜索）

Date: 2026-12-16

## What it does

`bfs.py` walks a graph level by level from a start node, and
finds a shortest path (fewest edges) between two nodes.

## Approach

- The graph is an adjacency list: a dict from node to neighbors.
- A queue (`collections.deque`) holds nodes waiting to be visited;
  a set tracks nodes already seen, so each node is queued once.
- Because nodes are visited in order of distance from the start,
  the first time the goal is reached is via a shortest path.
  Recording each node's parent lets us rebuild that path.
- Runs in O(V + E) time. Unreachable goals return `None`.

## Run

```bash
python3 day-16/bfs.py
```

The script runs a small set of `assert` self-tests first, then
prints the BFS order and a shortest path for a sample graph.
