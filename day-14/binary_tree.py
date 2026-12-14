"""Day 14: binary tree traversal.

Build a small binary tree and walk it three ways: inorder,
preorder, and postorder.
"""


class Node:
    """One node of the tree, holding a value and two children."""

    def __init__(
        self,
        value: int,
        left: "Node | None" = None,
        right: "Node | None" = None,
    ) -> None:
        self.value = value
        self.left = left
        self.right = right


def inorder(node: Node | None) -> list[int]:
    """Left subtree, then the node, then the right subtree."""
    if node is None:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)


def preorder(node: Node | None) -> list[int]:
    """The node first, then left, then right."""
    if node is None:
        return []
    return [node.value] + preorder(node.left) + preorder(node.right)


def postorder(node: Node | None) -> list[int]:
    """Left, then right, then the node last."""
    if node is None:
        return []
    return postorder(node.left) + postorder(node.right) + [node.value]


def main() -> None:
    #        4
    #      /   \
    #     2     6
    #    / \   / \
    #   1   3 5   7
    tree = Node(
        4,
        Node(2, Node(1), Node(3)),
        Node(6, Node(5), Node(7)),
    )
    print(f"inorder:   {inorder(tree)}")
    print(f"preorder:  {preorder(tree)}")
    print(f"postorder: {postorder(tree)}")


if __name__ == "__main__":
    # Self-tests
    tree = Node(4, Node(2, Node(1), Node(3)), Node(6, Node(5), Node(7)))
    assert inorder(tree) == [1, 2, 3, 4, 5, 6, 7]
    assert preorder(tree) == [4, 2, 1, 3, 6, 5, 7]
    assert postorder(tree) == [1, 3, 2, 5, 7, 6, 4]
    assert inorder(None) == []
    assert preorder(None) == []
    assert postorder(None) == []
    single = Node(9)
    assert inorder(single) == [9]
    assert preorder(single) == [9]
    assert postorder(single) == [9]
    main()
