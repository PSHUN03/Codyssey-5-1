"""이중 연결 리스트(LinkedList).

각 노드가 앞 노드(prev)와 뒤 노드(next)를 함께 가리킨다.
맨 앞과 맨 뒤에 값이 없는 보초 노드(head, tail)를 하나씩 두어서,
"앞 노드가 없을 때" 같은 예외 분기 없이 모든 연결을 같은 방식으로 바꾼다.

대상 노드를 알고 있으면 삽입, 삭제, 맨 앞으로 이동은 연결 4개 이하만
바꾸면 끝나므로 리스트 길이와 상관없이 O(1)이다.
"""


class Node:
    """리스트의 노드 하나. value와 앞뒤 노드 참조를 가진다."""

    def __init__(self, value=None):
        self.value = value
        self.prev = None
        self.next = None


class LinkedList:
    """보초 노드를 쓰는 이중 연결 리스트."""

    def __init__(self):
        self.head = Node()  # 보초: 첫 노드의 앞
        self.tail = Node()  # 보초: 마지막 노드의 뒤
        self.head.next = self.tail
        self.tail.prev = self.head
        self._size = 0

    def __len__(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    # ----- 내부 연결 작업 -------------------------------------------------
    def _link_after(self, base, node):
        """base 바로 뒤에 node를 끼운다. O(1)"""
        node.prev = base
        node.next = base.next
        base.next.prev = node
        base.next = node
        self._size += 1

    def _unlink(self, node):
        """node를 리스트에서 떼어 낸다. 앞뒤 노드를 서로 이어 준다. O(1)"""
        node.prev.next = node.next
        node.next.prev = node.prev
        node.prev = None
        node.next = None
        self._size -= 1

    # ----- 삽입 -----------------------------------------------------------
    def push_front(self, value):
        """맨 앞에 값을 넣고 새 노드를 돌려준다."""
        node = Node(value)
        self._link_after(self.head, node)
        return node

    def push_back(self, value):
        """맨 뒤에 값을 넣고 새 노드를 돌려준다."""
        node = Node(value)
        self._link_after(self.tail.prev, node)
        return node

    # ----- 삭제 -----------------------------------------------------------
    def pop_front(self):
        """맨 앞 값을 꺼낸다. 비어 있으면 IndexError."""
        if self.is_empty():
            raise IndexError("pop_front from empty LinkedList")
        node = self.head.next
        self._unlink(node)
        return node.value

    def pop_back(self):
        """맨 뒤 값을 꺼낸다. 비어 있으면 IndexError."""
        if self.is_empty():
            raise IndexError("pop_back from empty LinkedList")
        node = self.tail.prev
        self._unlink(node)
        return node.value

    def remove(self, node):
        """알고 있는 노드를 지우고 그 값을 돌려준다."""
        self._unlink(node)
        return node.value

    # ----- 이동 -----------------------------------------------------------
    def move_to_front(self, node):
        """알고 있는 노드를 맨 앞으로 옮긴다. 떼어 낸 뒤 head 뒤에 다시 붙인다."""
        if self.head.next is node:
            return
        self._unlink(node)
        self._link_after(self.head, node)

    # ----- 조회와 순회 ----------------------------------------------------
    def first(self):
        """맨 앞 노드. 비어 있으면 None."""
        return None if self.is_empty() else self.head.next

    def last(self):
        """맨 뒤 노드. 비어 있으면 None."""
        return None if self.is_empty() else self.tail.prev

    def iter_forward(self):
        """앞에서부터 값을 하나씩 내보낸다."""
        node = self.head.next
        while node is not self.tail:
            yield node.value
            node = node.next

    def iter_backward(self):
        """뒤에서부터 값을 하나씩 내보낸다."""
        node = self.tail.prev
        while node is not self.head:
            yield node.value
            node = node.prev

    def to_list(self):
        """앞에서부터 순회한 값을 list로 돌려준다(append만 사용)."""
        values = []
        for value in self.iter_forward():
            values.append(value)
        return values

    def to_list_backward(self):
        values = []
        for value in self.iter_backward():
            values.append(value)
        return values
