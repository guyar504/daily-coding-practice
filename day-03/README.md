# Day 3: Palindrome Check（回文判断）

Date: 2026-12-03

判断一个字符串去掉大小写、空格和标点后，正读反读是否相同。

## 做法

- 先清洗字符串：只保留字母和数字，统一转小写。
- 用双指针从两端向中间比较，遇到不同字符即返回 `False`，全部相同返回 `True`。
- 空字符串和单个字符视为回文。

## 运行

```bash
python3 day-03/palindrome_check.py
```

输出示例：

```text
'racecar': True
'A man, a plan, a canal: Panama': True
'hello': False
All palindrome checks passed.
```

文件末尾的 `assert` 是自测用例，运行即验证。
