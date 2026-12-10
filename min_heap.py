"""최소 힙(MinHeap).

완전 이진 트리를 배열에 저장한다. i번 칸의
- 부모는 (i - 1) // 2
- 왼쪽 자식은 2 * i + 1, 오른쪽 자식은 2 * i + 2
이다. 부모의 우선순위가 항상 자식보다 작거나 같다(힙 성질).

배열에는 끝에 추가(append)와 끝에서 제거(pop)만 쓴다.
우선순위가 같으면 먼저 넣은 항목이 먼저 나오도록 넣은 순서(order)를 함께 비교한다.
"""


class HeapItem:
    """힙의 칸 하나."""

    def __init__(self, priority, order, value):
        self.priority = priority
        self.order = order
        self.value = value

    def is_before(self, other):
        """self가 other보다 먼저 나와야 하면 True."""
        if self.priority != other.priority:
            return self.priority < other.priority
        return self.order < other.order


class MinHeap:
    """(우선순위, 값) 쌍을 저장하는 최소 힙."""

    def __init__(self):
        self._items = []
        self._counter = 0

    def __len__(self):
        return len(self._items)

    def is_empty(self):
        return len(self._items) == 0

    def push(self, priority, value):
        """끝에 넣고 부모와 비교하며 위로 올린다(상향 조정). O(log n)"""
        self._items.append(HeapItem(priority, self._counter, value))
        self._counter += 1
        self._sift_up(len(self._items) - 1)

    def peek(self):
        """가장 작은 (우선순위, 값). 꺼내지 않는다. 비어 있으면 IndexError."""
        if self.is_empty():
            raise IndexError("peek from empty MinHeap")
        top = self._items[0]
        return top.priority, top.value

    def pop(self):
        """가장 작은 (우선순위, 값)을 꺼낸다.

        맨 끝 칸을 맨 위로 옮긴 뒤 자식과 비교하며 아래로 내린다(하향 조정). O(log n)
        """
        if self.is_empty():
            raise IndexError("pop from empty MinHeap")
        top = self._items[0]
        last = self._items.pop()
        if not self.is_empty():
            self._items[0] = last
            self._sift_down(0)
        return top.priority, top.value

    def _swap(self, i, j):
        self._items[i], self._items[j] = self._items[j], self._items[i]

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if not self._items[index].is_before(self._items[parent]):
                break
            self._swap(index, parent)
            index = parent

    def _sift_down(self, index):
        size = len(self._items)
        while True:
            smallest = index
            left = 2 * index + 1
            right = left + 1
            if left < size and self._items[left].is_before(self._items[smallest]):
                smallest = left
            if right < size and self._items[right].is_before(self._items[smallest]):
                smallest = right
            if smallest == index:
                return
            self._swap(index, smallest)
            index = smallest
