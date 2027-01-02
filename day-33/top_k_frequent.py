"""Day 33: Top K Frequent Elements（前 K 个高频元素）。

给定列表 nums 和 k，返回出现次数最多的 k 个元素（顺序不限）。

做法：先 Counter 数频次，再用大小为 k 的最小堆保留当前前 k 名：
堆顶是前 k 名里最弱的，新元素比它强就换掉。
不用把全部元素排序，k 小时更快。接 Day 27 的堆。
"""

import heapq
from collections import Counter


def top_k_frequent(nums, k):
    counts = Counter(nums)
    heap = []  # (频次, 元素)，堆顶最弱
    for num, cnt in counts.items():
        heapq.heappush(heap, (cnt, num))
        if len(heap) > k:
            heapq.heappop(heap)
    return [num for _, num in heap]


if __name__ == "__main__":
    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert top_k_frequent([1], 1) == [1]
    assert sorted(top_k_frequent([4, 4, 5, 5, 5, 6], 3)) == [4, 5, 6]
    print("All tests passed.")
