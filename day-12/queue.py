"""Day 12: queue.

A first-in, first-out (FIFO) queue built on collections.deque,
with enqueue, dequeue, peek, and size checks.
"""

from collections import deque


class Queue:
    """A FIFO queue of integers."""

    def __init__(self) -> None:
        self._items: deque[int] = deque()

    def enqueue(self, value: int) -> None:
        """Add a value to the back of the queue."""
        self._items.append(value)

    def dequeue(self) -> int:
        """Remove and return the value at the front of the queue."""
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def peek(self) -> int:
        """Return the value at the front without removing it."""
        if self.is_empty():
            raise IndexError("peek at empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        """Return True if the queue holds nothing."""
        return len(self._items) == 0

    def __len__(self) -> int:
        return len(self._items)


def main() -> None:
    queue = Queue()
    for value in [10, 20, 30]:
        queue.enqueue(value)
    while not queue.is_empty():
        print(queue.dequeue())


if __name__ == "__main__":
    # Self-tests
    q = Queue()
    assert q.is_empty() is True
    assert len(q) == 0
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    assert len(q) == 3
    assert q.peek() == 1
    assert len(q) == 3
    assert q.dequeue() == 1
    assert q.dequeue() == 2
    q.enqueue(4)
    assert q.dequeue() == 3
    assert q.dequeue() == 4
    assert q.is_empty() is True
    try:
        q.dequeue()
    except IndexError:
        pass
    else:
        raise AssertionError("dequeue from empty queue should raise")
    main()
