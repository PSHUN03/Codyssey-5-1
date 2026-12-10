"""자료구조와 명령어 동작 테스트. 실행: python -m unittest -v (5-1 폴더에서)"""

import os
import sys
import unittest

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from binary_search_tree import BinarySearchTree  # noqa: E402
from binary_tree import BinaryTree  # noqa: E402
from deque import Deque  # noqa: E402
from dynamic_array import DynamicArray  # noqa: E402
from hash_map import HashMap, fnv1a_hash  # noqa: E402
from linked_list import LinkedList  # noqa: E402
from main import MiniRedis, tokenize  # noqa: E402
from min_heap import MinHeap  # noqa: E402


class LinkedListTest(unittest.TestCase):
    def test_remove_and_move_keep_both_directions(self):
        items = LinkedList()
        nodes = []
        for value in "ABCDE":
            nodes.append(items.push_back(value))
        items.remove(nodes[2])
        items.move_to_front(nodes[3])
        self.assertEqual(items.to_list(), ["D", "A", "B", "E"])
        self.assertEqual(items.to_list_backward(), ["E", "B", "A", "D"])
        self.assertEqual(len(items), 4)

    def test_pop_both_ends_and_empty(self):
        items = LinkedList()
        items.push_front(2)
        items.push_front(1)
        items.push_back(3)
        self.assertEqual((items.pop_front(), items.pop_back(), items.pop_back()), (1, 3, 2))
        with self.assertRaises(IndexError):
            items.pop_front()


class HashMapTest(unittest.TestCase):
    def test_hash_is_deterministic_and_32bit(self):
        self.assertEqual(fnv1a_hash("city"), fnv1a_hash("city"))
        self.assertTrue(0 <= fnv1a_hash("가나다") < 2 ** 32)

    def test_put_get_update_remove(self):
        table = HashMap()
        self.assertTrue(table.put("a", "1"))
        self.assertFalse(table.put("a", "2"))
        self.assertEqual((table.get("a"), len(table)), ("2", 1))
        self.assertTrue(table.remove("a"))
        self.assertFalse(table.remove("a"))
        self.assertIsNone(table.get("a"))

    def test_resize_happens_after_exceeding_load_factor(self):
        table = HashMap()
        for number in range(6):
            table.put(f"k{number}", str(number))
        self.assertEqual(table.capacity, 8)  # 6/8 = 0.75 는 초과가 아니다.
        table.put("k6", "6")
        self.assertEqual(table.capacity, 16)
        for number in range(7):
            self.assertEqual(table.get(f"k{number}"), str(number))

    def test_many_keys_survive_multiple_resizes(self):
        table = HashMap()
        for number in range(500):
            table.put(f"key-{number}", number)
        self.assertEqual(len(table), 500)
        self.assertEqual(len(table.keys()), 500)
        for number in range(500):
            self.assertEqual(table.get(f"key-{number}"), number)
        self.assertLessEqual(table.load_factor(), 0.75)


class MinHeapTest(unittest.TestCase):
    def test_pops_in_ascending_priority(self):
        heap = MinHeap()
        for priority in [7, 2, 9, 4, 1, 8, 3, 6, 5, 0]:
            heap.push(priority, f"v{priority}")
        popped = []
        while not heap.is_empty():
            popped.append(heap.pop()[0])
        self.assertEqual(popped, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9])

    def test_equal_priority_keeps_insert_order(self):
        heap = MinHeap()
        heap.push(1, "first")
        heap.push(1, "second")
        self.assertEqual(heap.pop(), (1, "first"))


class CommandTest(unittest.TestCase):
    def setUp(self):
        self.server = MiniRedis()

    def run_lines(self, *lines):
        outputs = []
        for line in lines:
            outputs.append(self.server.execute(line))
        return outputs

    def test_return_formats(self):
        self.assertEqual(
            self.run_lines("SET a 1", "get a", "GET b", "EXISTS a", "DEL a", "DEL a", "DBSIZE", "KEYS"),
            ["OK", '"1"', "(nil)", "(integer) 1", "(integer) 1", "(integer) 0", "(integer) 0", "(empty array)"],
        )

    def test_error_formats_keep_user_case(self):
        self.assertEqual(self.server.execute("Lookup x"), "(error) ERR unknown command 'Lookup'")
        self.assertEqual(self.server.execute("keys x"), "(error) ERR wrong number of arguments for 'keys' command")
        self.assertEqual(self.server.execute("SET a"), "(error) ERR wrong number of arguments for 'SET' command")

    def test_quoted_value(self):
        self.assertEqual(tokenize('SET msg "hello world"'), ["SET", "msg", "hello world"])
        self.run_lines('SET msg "hello world"')
        self.assertEqual(self.server.execute("GET msg"), '"hello world"')

    def test_blank_line(self):
        self.assertIsNone(self.server.execute("   "))


class BonusTest(unittest.TestCase):
    def test_dynamic_array_doubles(self):
        array = DynamicArray(capacity=1)
        for value in range(5):
            array.append(value)
        self.assertEqual((array.capacity, array.to_list()), (8, [0, 1, 2, 3, 4]))
        self.assertEqual(array.pop(), 4)

    def test_deque_both_ends(self):
        deque = Deque()
        deque.push_back(2)
        deque.push_front(1)
        self.assertEqual((deque.peek_front(), deque.peek_back()), (1, 2))

    def test_tree_traversals(self):
        tree = BinaryTree.from_level_order([1, 2, 3, 4, 5, None, 7])
        self.assertEqual(tree.preorder(), [1, 2, 4, 5, 3, 7])
        self.assertEqual(tree.inorder(), [4, 2, 5, 1, 3, 7])
        self.assertEqual(tree.postorder(), [4, 5, 2, 7, 3, 1])
        self.assertEqual(tree.level_order(), [1, 2, 3, 4, 5, 7])

    def test_bst_inorder_is_sorted_after_deletes(self):
        tree = BinarySearchTree()
        for value in [50, 30, 70, 20, 40, 60, 80, 65]:
            tree.insert(value)
        for value in [20, 70, 30]:
            self.assertTrue(tree.delete(value))
        self.assertEqual(tree.inorder(), [40, 50, 60, 65, 80])
        self.assertFalse(tree.search(70))


if __name__ == "__main__":
    unittest.main()
