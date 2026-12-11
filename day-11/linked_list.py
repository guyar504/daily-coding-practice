"""Day 11: singly linked list.

A small linked list supporting append, prepend, search, delete,
and in-place reversal.
"""


class Node:
    """One element of the list, holding a value and the next node."""

    def __init__(self, value: int, next_node: "Node | None" = None) -> None:
        self.value = value
        self.next = next_node


class LinkedList:
    """A singly linked list of integers."""

    def __init__(self) -> None:
        self.head: Node | None = None

    def append(self, value: int) -> None:
        """Add a value at the end of the list."""
        if self.head is None:
            self.head = Node(value)
            return
        node = self.head
        while node.next is not None:
            node = node.next
        node.next = Node(value)

    def prepend(self, value: int) -> None:
        """Add a value at the front of the list."""
        self.head = Node(value, self.head)

    def contains(self, value: int) -> bool:
        """Return True if the list holds the value."""
        node = self.head
        while node is not None:
            if node.value == value:
                return True
            node = node.next
        return False

    def delete(self, value: int) -> bool:
        """Remove the first node holding value; True if one was removed."""
        node = self.head
        previous: Node | None = None
        while node is not None:
            if node.value == value:
                if previous is None:
                    self.head = node.next
                else:
                    previous.next = node.next
                return True
            previous, node = node, node.next
        return False

    def reverse(self) -> None:
        """Reverse the list in place."""
        previous: Node | None = None
        node = self.head
        while node is not None:
            node.next, previous, node = previous, node, node.next
        self.head = previous

    def to_list(self) -> list[int]:
        """Return the list contents as a plain Python list."""
        values: list[int] = []
        node = self.head
        while node is not None:
            values.append(node.value)
            node = node.next
        return values


def main() -> None:
    numbers = LinkedList()
    for value in [1, 2, 3]:
        numbers.append(value)
    numbers.prepend(0)
    print(numbers.to_list())
    numbers.reverse()
    print(numbers.to_list())


if __name__ == "__main__":
    # Self-tests
    lst = LinkedList()
    assert lst.to_list() == []
    assert lst.contains(1) is False
    assert lst.delete(1) is False
    lst.append(1)
    lst.append(2)
    lst.append(3)
    assert lst.to_list() == [1, 2, 3]
    lst.prepend(0)
    assert lst.to_list() == [0, 1, 2, 3]
    assert lst.contains(2) is True
    assert lst.contains(9) is False
    assert lst.delete(2) is True
    assert lst.to_list() == [0, 1, 3]
    assert lst.delete(9) is False
    lst.reverse()
    assert lst.to_list() == [3, 1, 0]
    main()
