"""이진 탐색 트리(BinarySearchTree). 보너스 4.

모든 노드에서 "왼쪽 서브트리 < 노드 < 오른쪽 서브트리"를 지킨다.
그래서 중위 순회를 하면 작은 값부터 정렬된 순서로 나온다.

탐색, 삽입, 삭제는 트리 높이 h만큼 내려가므로 O(h)다.
값을 무작위 순서로 넣으면 h가 log n에 가깝지만, 정렬된 순서로 넣으면
한쪽으로만 자라서 h = n이 된다(연결 리스트와 같아짐).
"""

from binary_tree import TreeNode, _height, _inorder


class BinarySearchTree:
    def __init__(self):
        self.root = None
        self._size = 0

    def __len__(self):
        return self._size

    def insert(self, value):
        """넣었으면 True, 이미 있던 값이면 False."""
        if self.root is None:
            self.root = TreeNode(value)
            self._size += 1
            return True
        node = self.root
        while True:
            if value == node.value:
                return False
            if value < node.value:
                if node.left is None:
                    node.left = TreeNode(value)
                    break
                node = node.left
            else:
                if node.right is None:
                    node.right = TreeNode(value)
                    break
                node = node.right
        self._size += 1
        return True

    def search(self, value):
        """값이 있으면 True. 비교 결과에 따라 왼쪽이나 오른쪽 한쪽으로만 내려간다."""
        node = self.root
        while node is not None:
            if value == node.value:
                return True
            node = node.left if value < node.value else node.right
        return False

    def delete(self, value):
        """지웠으면 True, 없던 값이면 False."""
        self.root, removed = _delete(self.root, value)
        if removed:
            self._size -= 1
        return removed

    def inorder(self):
        result = []
        _inorder(self.root, result)
        return result

    def height(self):
        return _height(self.root)


def _delete(node, value):
    """value를 지운 서브트리의 새 루트와 삭제 여부를 돌려준다.

    - 자식이 없으면: 그냥 뗀다.
    - 자식이 하나면: 그 자식을 자기 자리에 올린다.
    - 자식이 둘이면: 오른쪽 서브트리의 가장 작은 값(중위 후속자)으로 값을 바꾸고,
      그 후속자를 오른쪽 서브트리에서 지운다.
    """
    if node is None:
        return None, False
    if value < node.value:
        node.left, removed = _delete(node.left, value)
        return node, removed
    if value > node.value:
        node.right, removed = _delete(node.right, value)
        return node, removed
    if node.left is None:
        return node.right, True
    if node.right is None:
        return node.left, True
    successor = node.right
    while successor.left is not None:
        successor = successor.left
    node.value = successor.value
    node.right, _ = _delete(node.right, successor.value)
    return node, True
