# Day 14: Binary Tree Traversal（二叉树遍历）

Date: 2026-12-14

## What it does

`binary_tree.py` builds a small binary tree and walks it three
ways, returning the values as a list each time.

## Approach

- Each `Node` holds a value plus `left` and `right` children
  (either may be `None`).
- Inorder: left subtree, node, right subtree. On a binary search
  tree this visits values in sorted order.
- Preorder: node, left, right. Useful for copying a tree.
- Postorder: left, right, node. Useful for deleting a tree,
  since children are handled before their parent.
- All three are recursive and visit every node once: O(n) time.

## Run

```bash
python3 day-14/binary_tree.py
```

The script runs a small set of `assert` self-tests first, then
prints the three traversals of the sample tree.
