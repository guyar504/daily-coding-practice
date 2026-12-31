"""Day 31: LRU Cache（LRU 缓存）。

容量固定的缓存：get(key) 命中返回 value 并把该键变「最近使用」，
未命中返回 -1；put(key, value) 写入，超容量时淘汰最久未用的键。

做法：OrderedDict 保持使用顺序——命中或写入时 move_to_end，
淘汰时 popitem(last=False) 拿掉最前面的。两个操作都是 O(1)。
"""

from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


if __name__ == "__main__":
    c = LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(1) == 1      # 1 变最近使用
    c.put(3, 3)               # 淘汰最久未用的 2
    assert c.get(2) == -1
    assert c.get(3) == 3
    c.put(1, 10)              # 更新已有键
    assert c.get(1) == 10
    print("All tests passed.")
