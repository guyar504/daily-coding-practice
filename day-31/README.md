# Day 31: LRU Cache（LRU 缓存）

容量固定的缓存，超容量时淘汰最久未使用的键；
`get` 命中和 `put` 写入都把键刷新为最近使用。

## 做法

`OrderedDict` 保持使用顺序：命中/写入 `move_to_end`，
淘汰 `popitem(last=False)`。get/put 都是 O(1)，
不用手写双向链表加哈希表。

- 时间复杂度：O(1) 每次操作
- 空间复杂度：O(capacity)

## 运行

```bash
python3 day-31/lru_cache.py
```
