# Day 32: Trie（前缀树）

`insert(word)` 插入，`search(word)` 查整词，`starts_with(prefix)` 查前缀。

## 做法

每节点一个 children 字典加 is_end 标记，逐字符下行，
共享前缀的词共用路径。自动补全、拼写检查的底座。

- 时间复杂度：O(L)，L 为词长
- 空间复杂度：O(总字符数)

## 运行

```bash
python3 day-32/trie.py
```
