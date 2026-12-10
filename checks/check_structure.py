"""이중 연결 리스트 양방향 순회와 최소 힙 꺼낸 순서를 확인한다.

실행: python checks/check_structure.py  (5-1 폴더에서)
"""

import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from linked_list import LinkedList  # noqa: E402
from min_heap import MinHeap  # noqa: E402


def joined(values):
    return " ".join(values)


def same_reversed(forward, backward):
    """forward를 뒤집은 것이 backward와 같은지 직접 비교한다."""
    if len(forward) != len(backward):
        return False
    last = len(forward) - 1
    for index in range(len(forward)):
        if forward[index] != backward[last - index]:
            return False
    return True


def main():
    items = LinkedList()
    items.push_back("A")
    middle = items.push_back("B")
    node_c = items.push_back("C")
    items.push_back("D")
    print("처음 앞에서부터:", joined(items.to_list()))

    items.remove(middle)
    forward, backward = items.to_list(), items.to_list_backward()
    print("가운데(B)를 지운 뒤 앞에서부터:", joined(forward))
    print("가운데(B)를 지운 뒤 뒤에서부터:", joined(backward))
    print("서로 역순인가:", same_reversed(forward, backward))

    items.move_to_front(node_c)
    forward, backward = items.to_list(), items.to_list_backward()
    print("C를 맨 앞으로 옮긴 뒤 앞에서부터:", joined(forward))
    print("C를 맨 앞으로 옮긴 뒤 뒤에서부터:", joined(backward))
    print("서로 역순인가:", same_reversed(forward, backward))

    print("pop_front:", items.pop_front(), "/ pop_back:", items.pop_back(), "/ 남은 것:", joined(items.to_list()))
    items.push_front("Z")
    print("push_front(Z) 뒤 앞에서부터:", joined(items.to_list()), "/ 길이:", len(items))

    heap = MinHeap()
    pairs = [(8, "eight"), (3, "three"), (9, "nine"), (1, "one"), (5, "five")]
    for priority, value in pairs:
        heap.push(priority, value)
    print("힙에 넣은 순서:", " ".join(f"({p},{v})" for p, v in pairs))
    print("넣은 뒤 개수:", len(heap), "/ peek:", heap.peek())
    popped = []
    while not heap.is_empty():
        priority, value = heap.pop()
        popped.append(f"({priority},{value})")
    print("힙에서 꺼낸 순서:", " ".join(popped))
    print("꺼낸 뒤 개수:", len(heap))


if __name__ == "__main__":
    main()
