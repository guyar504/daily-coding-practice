# Day 29: Union-Find（并查集）

维护互不相交的集合：`union(x, y)` 合并，`find(x)` 查代表元，
`connected(x, y)` 判断是否同组。

## 做法

parent 指针成树，find 爬到根并做路径压缩，union 按大小合并。
两个优化一起用，单次操作接近 O(1)（反 Ackermann）。

明天 Day 30 的 Kruskal 最小生成树正好用它判环。

- 时间复杂度：近 O(1) 均摊
- 空间复杂度：O(N)

## 运行

```bash
python3 day-29/union_find.py
```
