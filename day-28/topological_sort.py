"""Day 28: Topological Sort（拓扑排序）。

给定有向图 graph（邻接表：节点 -> [后继, ...]），返回一个拓扑顺序：
每条边 u -> v 中 u 都排在 v 前面。图中有环时返回 None。

做法：Kahn 算法。先算每个节点的入度，把入度为 0 的节点入队；
每次取出一个写入结果，并把它的后继入度减一，减到 0 就入队。
最后结果长度小于节点总数，说明剩下的节点互相等、成环。

接 Day 27 的图线：Dijkstra 处理带权最短路，拓扑排序处理先后依赖。
"""


def topological_sort(graph: dict):
    indegree = {node: 0 for node in graph}
    for node, neighbors in graph.items():
        for nb in neighbors:
            indegree[nb] = indegree.get(nb, 0) + 1
    queue = [n for n, d in indegree.items() if d == 0]
    order = []
    while queue:
        node = queue.pop(0)
        order.append(node)
        for nb in graph.get(node, []):
            indegree[nb] -= 1
            if indegree[nb] == 0:
                queue.append(nb)
    return order if len(order) == len(indegree) else None


if __name__ == "__main__":
    graph = {"A": ["C"], "B": ["C", "D"], "C": ["E"], "D": ["E"], "E": []}
    order = topological_sort(graph)
    pos = {n: i for i, n in enumerate(order)}
    assert all(pos[u] < pos[v] for u, vs in graph.items() for v in vs)
    assert topological_sort({"A": ["B"], "B": ["A"]}) is None  # 有环
    assert topological_sort({}) == []
    assert topological_sort({"A": []}) == ["A"]
    print("All tests passed.")
