"""Day 30: Kruskal's Minimum Spanning Tree（Kruskal 最小生成树）。

给定无向带权边列表 edges=[(u, v, w), ...]，返回最小生成树的
边列表和总权重。图不连通时返回已选的森林（边数少于节点数-1）。

做法：边按权重从小到大排，逐条考虑：两端不在同一集合就选它
并合并集合（用 Day 29 的并查集判环），同集合就跳过（选了成环）。
贪心成立靠割性质：最便宜的跨割边必在某棵最小生成树里。
"""


class UnionFind:
    def __init__(self):
        self.parent = {}

    def find(self, x):
        self.parent.setdefault(x, x)
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        self.parent[ry] = rx
        return True


def kruskal(edges):
    uf = UnionFind()
    chosen, total = [], 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if uf.union(u, v):
            chosen.append((u, v, w))
            total += w
    return chosen, total


if __name__ == "__main__":
    edges = [("A", "B", 4), ("A", "C", 1), ("C", "B", 2),
             ("B", "D", 1), ("C", "D", 5)]
    chosen, total = kruskal(edges)
    assert total == 4 and len(chosen) == 3
    assert kruskal([]) == ([], 0)
    chosen, total = kruskal([("A", "B", 3), ("C", "D", 2)])  # 不连通
    assert total == 5 and len(chosen) == 2
    print("All tests passed.")
