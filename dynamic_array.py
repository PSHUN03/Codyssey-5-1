"""동적 배열(DynamicArray). 보너스 1.

크기가 고정된 저장 공간([None] * capacity)을 쓰다가, 꽉 차면 2배 크기의
새 공간을 만들어 값을 옮긴다. HashMap의 버킷 확장과 같은 원리다.

- append: 보통 O(1). 확장이 일어나는 순간만 O(n)이지만, 2배씩 늘리므로
  n번 추가할 때 옮기는 총량이 2n을 넘지 않아 평균(분할 상환) O(1)이다.
- pop(끝에서 꺼내기), get, set: O(1)
"""


class DynamicArray:
    def __init__(self, capacity=2):
        if capacity < 1:
            raise ValueError("capacity must be positive")
        self._data = [None] * capacity
        self._size = 0
        self.grow_count = 0

    def __len__(self):
        return self._size

    @property
    def capacity(self):
        return len(self._data)

    def _check_index(self, index):
        if index < 0 or index >= self._size:
            raise IndexError(f"index {index} out of range (size {self._size})")

    def get(self, index):
        self._check_index(index)
        return self._data[index]

    def set(self, index, value):
        """이미 있는 칸의 값을 바꾼다."""
        self._check_index(index)
        self._data[index] = value

    def append(self, value):
        if self._size == len(self._data):
            self._grow(len(self._data) * 2)
        self._data[self._size] = value
        self._size += 1

    def pop(self):
        """맨 끝 값을 꺼낸다."""
        if self._size == 0:
            raise IndexError("pop from empty DynamicArray")
        self._size -= 1
        value = self._data[self._size]
        self._data[self._size] = None  # 참조를 끊어 둔다.
        return value

    def _grow(self, new_capacity):
        """새 공간을 만들고 앞에서부터 차례로 옮긴다."""
        new_data = [None] * new_capacity
        for index in range(self._size):
            new_data[index] = self._data[index]
        self._data = new_data
        self.grow_count += 1

    def to_list(self):
        result = []
        for index in range(self._size):
            result.append(self._data[index])
        return result
