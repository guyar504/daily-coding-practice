"""Day 32: Trie（前缀树）。

支持 insert(word) 插入、search(word) 查整词、
starts_with(prefix) 查前缀是否存在。

做法：每个节点一个 children 字典和 is_end 标记；插入/查找都
逐字符往下走，共享前缀的词共用同一条路径。
"""


class Trie:
    def __init__(self):
        self.children = {}
        self.is_end = False

    def insert(self, word: str):
        node = self
        for ch in word:
            node = node.children.setdefault(ch, Trie())
        node.is_end = True

    def _walk(self, s: str):
        node = self
        for ch in s:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) is not None


if __name__ == "__main__":
    t = Trie()
    for w in ["apple", "app", "banana"]:
        t.insert(w)
    assert t.search("apple") and t.search("app")
    assert not t.search("appl")       # 是前缀但不是整词
    assert t.starts_with("appl")
    assert t.starts_with("ban")
    assert not t.starts_with("cat")
    print("All tests passed.")
