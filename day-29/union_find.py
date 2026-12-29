"""Day 29: Union-Find（并查集）。

维护若干互不相交的集合，支持 union(x, y) 合并、find(x) 查代表元、
connected(x, y) 判断是否同组。

做法：每个节点记一个 parent，find 沿 parent 爬到根，途中把节点
直接挂到根下（路径压缩）；union 把小树挂到大树下（按大小合并）。
两者一起用，单次操作接近 O(1)。
"""


class UnionFind:
    def __init__(self):
        self.parent = {}
        self.size = {}

    def find(self, x):
        if x not in self.parent:
            self.parent[x] = x
            self.size[x] = 1
            return x
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:  # 路径压缩
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.size[rx] < self.size[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        self.size[rx] += self.size[ry]
        return True

    def connected(self, x, y):
        return self.find(x) == self.find(y)


if __name__ == "__main__":
    uf = UnionFind()
    assert not uf.connected("A", "B")
    assert uf.union("A", "B")
    assert uf.connected("A", "B")
    assert not uf.union("A", "B")  # 已同组
    uf.union("C", "D")
    assert not uf.connected("A", "C")
    uf.union("B", "C")
    assert uf.connected("A", "D")
    print("All tests passed.")
