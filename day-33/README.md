# Day 33: Top K Frequent Elements（前 K 个高频元素）

给定列表和 k，返回出现次数最多的 k 个元素（顺序不限）。

## 做法

Counter 数频次，大小为 k 的最小堆保留当前前 k 名，
堆顶是最弱的一个，强者换入。接 Day 27 Dijkstra 的堆。

- 时间复杂度：O(N log k)
- 空间复杂度：O(N)

## 运行

```bash
python3 day-33/top_k_frequent.py
```
