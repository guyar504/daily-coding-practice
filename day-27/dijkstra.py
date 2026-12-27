"""Day 27: Dijkstra's Shortest Path（Dijkstra 最短路径）。

给定带非负权重的有向图 graph（邻接表：节点 -> [(邻居, 权重), ...]）
和起点 start，返回 start 到每个可达节点的最短距离。

做法：优先队列（最小堆）每次取出当前距离最小的未定节点；
因为边权非负，这个距离不可能再被更短的路径改小，可以定下来，
再用它松弛邻居。和 Day 16 的 BFS 是亲戚：BFS 是边权全为 1 时的特例，
队列换成优先队列就得到 Dijkstra。
"""

import heapq


def dijkstra(graph: dict, start) -> dict:
    dist = {start: 0}
    heap = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist.get(node, float("inf")):
            continue  # 堆里的旧记录，已有更短距离，跳过
        for neighbor, weight in graph.get(node, []):
            nd = d + weight
            if nd < dist.get(neighbor, float("inf")):
                dist[neighbor] = nd
                heapq.heappush(heap, (nd, neighbor))
    return dist


if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("D", 1)],
        "C": [("B", 2), ("D", 5)],
        "D": [],
    }
    assert dijkstra(graph, "A") == {"A": 0, "C": 1, "B": 3, "D": 4}
    assert dijkstra(graph, "D") == {"D": 0}
    assert dijkstra({}, "X") == {"X": 0}
    # 不可达节点不出现在结果里
    assert "Z" not in dijkstra({"A": [("B", 1)], "Z": []}, "A")
    # 更便宜的绕路胜过直达
    assert dijkstra({"A": [("B", 10), ("C", 1)], "C": [("B", 1)]}, "A")["B"] == 2
    print("All tests passed.")
