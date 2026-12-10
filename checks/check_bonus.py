"""보너스 4종(동적 배열, 덱, 이진 트리 순회, 이진 탐색 트리)을 확인한다.

실행: python checks/check_bonus.py  (5-1 폴더에서)
"""

import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from binary_search_tree import BinarySearchTree  # noqa: E402
from binary_tree import BinaryTree, render  # noqa: E402
from deque import Deque  # noqa: E402
from dynamic_array import DynamicArray  # noqa: E402


def show(values):
    return " ".join(str(value) for value in values)


def dynamic_array_demo():
    print("[1] 동적 배열")
    array = DynamicArray(capacity=2)
    for value in [10, 20, 30, 40, 50]:
        before = array.capacity
        array.append(value)
        grown = f" (확장 {before} -> {array.capacity})" if array.capacity != before else ""
        print(f"  append({value}) -> 크기 {len(array)} / 공간 {array.capacity}{grown}")
    array.set(1, 99)
    print("  set(1, 99) 뒤:", show(array.to_list()), "/ get(1) =", array.get(1))
    print("  pop() =", array.pop(), "/ 남은 값:", show(array.to_list()), "/ 확장 횟수:", array.grow_count)


def deque_demo():
    print("[2] 덱 (LinkedList 기반)")
    deque = Deque()
    deque.push_back(2)
    deque.push_back(3)
    deque.push_front(1)
    print("  push_back 2, push_back 3, push_front 1 ->", show(deque.to_list()))
    print("  pop_front =", deque.pop_front(), "/ pop_back =", deque.pop_back(), "/ 남은 값:", show(deque.to_list()))
    stack = Deque()
    queue = Deque()
    for value in [1, 2, 3]:
        stack.push_back(value)
        queue.push_back(value)
    stack_out = []
    queue_out = []
    while not stack.is_empty():
        stack_out.append(stack.pop_back())
        queue_out.append(queue.pop_front())
    print("  1,2,3을 넣고 스택처럼(pop_back) 꺼냄:", show(stack_out))
    print("  1,2,3을 넣고 큐처럼(pop_front) 꺼냄:", show(queue_out))


def tree_demo():
    print("[3] 이진 트리 순회")
    tree = BinaryTree.from_level_order([1, 2, 3, 4, 5, 6, 7])
    print("  레벨 순서 [1..7]로 만든 트리 (오른쪽이 위):")
    for line in render(tree.root).splitlines():
        print("    " + line)
    print("  전위:", show(tree.preorder()))
    print("  중위:", show(tree.inorder()))
    print("  후위:", show(tree.postorder()))
    print("  레벨:", show(tree.level_order()))


def bst_demo():
    print("[4] 이진 탐색 트리")
    balanced = BinarySearchTree()
    for value in [50, 30, 70, 20, 40, 60, 80]:
        balanced.insert(value)
    print("  50 30 70 20 40 60 80 순서로 넣음 -> 높이", balanced.height())
    for line in render(balanced.root).splitlines():
        print("    " + line)
    print("  중위 순회:", show(balanced.inorder()))
    print("  search(60) =", balanced.search(60), "/ search(65) =", balanced.search(65))
    print("  insert(60) 중복 =", balanced.insert(60))
    print("  delete(20) 자식 없음 =", balanced.delete(20), "->", show(balanced.inorder()))
    balanced.insert(65)
    print("  insert(65) 뒤 delete(70) 자식 둘 =", balanced.delete(70), "->", show(balanced.inorder()))
    print("  delete(30) 자식 하나 =", balanced.delete(30), "->", show(balanced.inorder()))
    print("  delete(99) 없는 값 =", balanced.delete(99), "/ 개수", len(balanced))
    skewed = BinarySearchTree()
    for value in [20, 30, 40, 50, 60, 70, 80]:
        skewed.insert(value)
    print("  20 30 40 50 60 70 80 (정렬 순서)로 넣음 -> 높이", skewed.height())
    for line in render(skewed.root).splitlines():
        print("    " + line)
    print("  중위 순회:", show(skewed.inorder()))


def main():
    dynamic_array_demo()
    deque_demo()
    tree_demo()
    bst_demo()


if __name__ == "__main__":
    main()
