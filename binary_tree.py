"""이진 트리와 순회. 보너스 3.

전위(루트-왼쪽-오른쪽), 중위(왼쪽-루트-오른쪽), 후위(왼쪽-오른쪽-루트)는
재귀로, 레벨 순회는 보너스 2의 Deque를 큐로 써서 구현한다.

from_level_order는 값 목록을 "i번의 자식은 2i+1, 2i+2" 규칙으로 트리에 놓는다.
MinHeap이 배열을 완전 이진 트리로 보는 방식과 같다. None은 빈 자리다.
"""

from deque import Deque


class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


class BinaryTree:
    def __init__(self, root=None):
        self.root = root

    @classmethod
    def from_level_order(cls, values):
        """레벨 순서 값 목록으로 트리를 만든다. values[0]이 루트다."""
        if len(values) == 0 or values[0] is None:
            return cls()
        nodes = []
        for value in values:
            nodes.append(None if value is None else TreeNode(value))
        for index in range(len(nodes)):
            node = nodes[index]
            if node is None:
                continue
            left = 2 * index + 1
            right = left + 1
            if left < len(nodes):
                node.left = nodes[left]
            if right < len(nodes):
                node.right = nodes[right]
        return cls(nodes[0])

    def preorder(self):
        result = []
        _preorder(self.root, result)
        return result

    def inorder(self):
        result = []
        _inorder(self.root, result)
        return result

    def postorder(self):
        result = []
        _postorder(self.root, result)
        return result

    def level_order(self):
        """가까운 층부터 왼쪽에서 오른쪽으로. 큐(Deque)에 자식을 차례로 넣는다."""
        result = []
        if self.root is None:
            return result
        queue = Deque()
        queue.push_back(self.root)
        while not queue.is_empty():
            node = queue.pop_front()
            result.append(node.value)
            if node.left is not None:
                queue.push_back(node.left)
            if node.right is not None:
                queue.push_back(node.right)
        return result

    def height(self):
        return _height(self.root)


def _preorder(node, result):
    if node is None:
        return
    result.append(node.value)
    _preorder(node.left, result)
    _preorder(node.right, result)


def _inorder(node, result):
    if node is None:
        return
    _inorder(node.left, result)
    result.append(node.value)
    _inorder(node.right, result)


def _postorder(node, result):
    if node is None:
        return
    _postorder(node.left, result)
    _postorder(node.right, result)
    result.append(node.value)


def _height(node):
    """노드 수 기준 높이. 빈 트리는 0."""
    if node is None:
        return 0
    left = _height(node.left)
    right = _height(node.right)
    return 1 + (left if left > right else right)


def render(node):
    """트리 모양을 글자로 그린다. 오른쪽 자식이 위, 왼쪽 자식이 아래에 오도록 옆으로 눕힌 모양이다."""
    lines = []
    _render(node, 0, lines)
    return "\n".join(lines)


def _render(node, depth, lines):
    if node is None:
        return
    _render(node.right, depth + 1, lines)
    lines.append("    " * depth + str(node.value))
    _render(node.left, depth + 1, lines)
