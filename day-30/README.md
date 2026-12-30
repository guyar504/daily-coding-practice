# Day 30: Kruskal's Minimum Spanning Tree（Kruskal 最小生成树）

给定无向带权边列表，返回最小生成树的边和总权重；
图不连通时返回最小生成森林。

## 做法

边按权重排序逐条选，两端已同集合（选了成环）就跳过。
判环用 Day 29 的并查集，贪心靠割性质保证最优。

- 时间复杂度：O(E log E)
- 空间复杂度：O(V + E)

## 运行

```bash
python3 day-30/kruskal.py
```
