"""덱(Deque). 보너스 2.

요구사항 1의 이중 연결 리스트(LinkedList) 위에 만든다.
양쪽 끝의 노드를 보초 노드로 바로 찾을 수 있어서 네 연산 모두 O(1)이다.

- 스택처럼 쓰기: push_back + pop_back
- 큐처럼 쓰기: push_back + pop_front
"""

from linked_list import LinkedList


class Deque:
    def __init__(self):
        self._list = LinkedList()

    def __len__(self):
        return len(self._list)

    def is_empty(self):
        return self._list.is_empty()

    def push_front(self, value):
        self._list.push_front(value)

    def push_back(self, value):
        self._list.push_back(value)

    def pop_front(self):
        if self.is_empty():
            raise IndexError("pop_front from empty Deque")
        return self._list.pop_front()

    def pop_back(self):
        if self.is_empty():
            raise IndexError("pop_back from empty Deque")
        return self._list.pop_back()

    def peek_front(self):
        if self.is_empty():
            raise IndexError("peek_front from empty Deque")
        return self._list.first().value

    def peek_back(self):
        if self.is_empty():
            raise IndexError("peek_back from empty Deque")
        return self._list.last().value

    def to_list(self):
        return self._list.to_list()
