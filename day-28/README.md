# Day 28: Topological Sort（拓扑排序）

给定有向图（邻接表），返回一个拓扑顺序：每条边 u -> v 中 u 都在 v 前面。
图中有环时返回 None。

## 做法

Kahn 算法：算入度，入度为 0 的节点先出，逐个削减后继入度。
结果凑不齐全部节点就说明有环。

接 Day 27 的图线：Dijkstra 处理带权最短路，拓扑排序处理先后依赖
（课程先修、任务排期都是它）。

- 时间复杂度：O(V + E)
- 空间复杂度：O(V + E)

## 运行

```bash
python3 day-28/topological_sort.py
```
