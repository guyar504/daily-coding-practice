"""Day 16: breadth-first search.

Walk a graph level by level from a start node, and find the
shortest path (fewest edges) between two nodes.
"""

from collections import deque

Graph = dict[str, list[str]]


def bfs_order(graph: Graph, start: str) -> list[str]:
    """Return the nodes reachable from start, in BFS visit order."""
    visited = {start}
    order: list[str] = []
    queue: deque[str] = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def shortest_path(graph: Graph, start: str, goal: str) -> list[str] | None:
    """Return a shortest path from start to goal, or None if unreachable."""
    if start == goal:
        return [start]
    parent: dict[str, str | None] = {start: None}
    queue: deque[str] = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph.get(node, []):
            if neighbor not in parent:
                parent[neighbor] = node
                if neighbor == goal:
                    path = [goal]
                    while parent[path[-1]] is not None:
                        path.append(parent[path[-1]])
                    return path[::-1]
                queue.append(neighbor)
    return None


def main() -> None:
    graph: Graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }
    print(f"BFS from A: {bfs_order(graph, 'A')}")
    print(f"Shortest path A -> F: {shortest_path(graph, 'A', 'F')}")


if __name__ == "__main__":
    # Self-tests
    graph: Graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
        "G": [],
    }
    assert bfs_order(graph, "A") == ["A", "B", "C", "D", "E", "F"]
    assert bfs_order(graph, "G") == ["G"]
    assert shortest_path(graph, "A", "F") == ["A", "C", "F"]
    assert shortest_path(graph, "A", "D") == ["A", "B", "D"]
    assert shortest_path(graph, "A", "A") == ["A"]
    assert shortest_path(graph, "A", "G") is None
    main()
