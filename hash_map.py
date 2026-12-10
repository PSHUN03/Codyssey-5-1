"""체이닝 방식 해시맵(HashMap).

- 해시 함수: 키 문자열의 UTF-8 바이트에 FNV-1a(32비트)를 적용한다. 내장 hash()는 쓰지 않는다.
- 인덱스: 해시값을 버킷 수로 나눈 나머지.
- 충돌: 같은 버킷에 떨어진 항목은 단일 연결 체인(Entry.next)으로 잇는다.
- 확장: 새 키를 저장한 뒤 로드 팩터(키 개수 / 버킷 수)가 0.75를 넘으면
  버킷 수를 2배로 늘린 새 배열을 만들고, 모든 항목의 인덱스를 다시 계산해 옮긴다.

버킷 배열(list)에는 인덱스 접근과 len()만 쓴다.
"""

FNV_OFFSET_BASIS = 2166136261
FNV_PRIME = 16777619
MASK_32 = 0xFFFFFFFF

DEFAULT_CAPACITY = 8
MAX_LOAD_FACTOR = 0.75


def fnv1a_hash(key):
    """문자열을 32비트 정수로 바꾼다.

    바이트 하나마다 XOR로 섞은 뒤 소수(FNV_PRIME)를 곱한다.
    곱셈 때문에 앞 글자의 영향이 뒤 비트 전체로 퍼져서, "ab"와 "ba"처럼
    글자 구성이 같은 키도 서로 다른 값이 나오기 쉽다.
    """
    value = FNV_OFFSET_BASIS
    for byte in key.encode("utf-8"):
        value = value ^ byte
        value = (value * FNV_PRIME) & MASK_32
    return value


class Entry:
    """체인의 칸 하나. 키, 값, 같은 버킷의 다음 칸."""

    def __init__(self, key, value, next_entry=None):
        self.key = key
        self.value = value
        self.next = next_entry


class HashMap:
    """문자열 키를 쓰는 체이닝 해시맵."""

    def __init__(self, capacity=DEFAULT_CAPACITY):
        if capacity < 1:
            raise ValueError("capacity must be positive")
        self._buckets = [None] * capacity
        self._size = 0
        self.resize_count = 0

    # ----- 상태 확인 ------------------------------------------------------
    def __len__(self):
        return self._size

    @property
    def capacity(self):
        return len(self._buckets)

    def load_factor(self):
        return self._size / len(self._buckets)

    def bucket_index(self, key):
        """키가 떨어질 버킷 번호. 확인 기록용으로도 쓴다."""
        return fnv1a_hash(key) % len(self._buckets)

    # ----- 내부 탐색 ------------------------------------------------------
    def _find_entry(self, key):
        """버킷 체인을 앞에서부터 따라가며 키가 같은 칸을 찾는다. 없으면 None."""
        entry = self._buckets[self.bucket_index(key)]
        while entry is not None:
            if entry.key == key:
                return entry
            entry = entry.next
        return None

    # ----- 저장, 조회, 삭제 ------------------------------------------------
    def put(self, key, value):
        """저장한다. 새 키면 True, 기존 키의 값만 바꿨으면 False.

        확장은 저장을 마친 뒤 로드 팩터를 보고 판단한다.
        """
        entry = self._find_entry(key)
        if entry is not None:
            entry.value = value
            return False
        index = self.bucket_index(key)
        self._buckets[index] = Entry(key, value, self._buckets[index])  # 체인 맨 앞에 붙인다.
        self._size += 1
        if self.load_factor() > MAX_LOAD_FACTOR:
            self._resize(len(self._buckets) * 2)
        return True

    def get(self, key, default=None):
        entry = self._find_entry(key)
        return default if entry is None else entry.value

    def contains(self, key):
        return self._find_entry(key) is not None

    def remove(self, key):
        """삭제한다. 지웠으면 True, 없던 키면 False."""
        index = self.bucket_index(key)
        previous = None
        entry = self._buckets[index]
        while entry is not None:
            if entry.key == key:
                if previous is None:
                    self._buckets[index] = entry.next
                else:
                    previous.next = entry.next
                self._size -= 1
                return True
            previous = entry
            entry = entry.next
        return False

    # ----- 전체 조회 ------------------------------------------------------
    def iter_entries(self):
        """모든 (키, 값)을 버킷 순서대로 내보낸다."""
        for index in range(len(self._buckets)):
            entry = self._buckets[index]
            while entry is not None:
                yield entry.key, entry.value
                entry = entry.next

    def keys(self):
        result = []
        for key, _ in self.iter_entries():
            result.append(key)
        return result

    def bucket_keys(self, index):
        """특정 버킷에 들어 있는 키 목록(체인 순서). 확인 기록용."""
        result = []
        entry = self._buckets[index]
        while entry is not None:
            result.append(entry.key)
            entry = entry.next
        return result

    # ----- 확장 -----------------------------------------------------------
    def _resize(self, new_capacity):
        """새 버킷 배열을 만들고 모든 칸을 새 인덱스로 옮긴다.

        Entry 객체를 그대로 옮겨 붙이므로 값은 복사되거나 사라지지 않는다.
        옮기는 도중에는 old_buckets를 끝까지 따라가므로 빠지는 칸이 없다.
        """
        old_buckets = self._buckets
        self._buckets = [None] * new_capacity
        for index in range(len(old_buckets)):
            entry = old_buckets[index]
            while entry is not None:
                next_entry = entry.next
                new_index = fnv1a_hash(entry.key) % new_capacity
                entry.next = self._buckets[new_index]
                self._buckets[new_index] = entry
                entry = next_entry
        self.resize_count += 1
