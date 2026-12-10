"""확장 전(버킷 8개) 같은 버킷 인덱스에 떨어지는 키 2개를 찾아 저장, 조회, 삭제를 확인한다.

실행: python checks/check_collision.py  (5-1 폴더에서)
"""

import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from hash_map import HashMap, fnv1a_hash  # noqa: E402

LETTERS = "abcdefghijklmnopqrstuvwxyz"


def find_collision(capacity):
    """두 글자 키를 차례로 만들어 보며, 앞서 본 키와 인덱스가 같은 첫 쌍을 찾는다."""
    seen_keys = []
    seen_indexes = []
    for first in LETTERS:
        for second in LETTERS:
            key = first + second
            index = fnv1a_hash(key) % capacity
            for position in range(len(seen_keys)):
                if seen_indexes[position] == index:
                    return seen_keys[position], key
            seen_keys.append(key)
            seen_indexes.append(index)
    return None


def main():
    table = HashMap()
    key_a, key_b = find_collision(table.capacity)
    table.put(key_a, "1")
    table.put(key_b, "2")
    table.put("city", "Busan")
    table.put("river", "Nakdong")
    print(f"버킷 {table.capacity} · 저장 {len(table)}개 · 로드 팩터 {table.load_factor():.3f}")
    print(f'{key_a} 해시 {fnv1a_hash(key_a)} -> 버킷 {table.bucket_index(key_a)}')
    print(f'{key_b} 해시 {fnv1a_hash(key_b)} -> 버킷 {table.bucket_index(key_b)}')
    print(f"버킷 {table.bucket_index(key_a)}의 체인:", " -> ".join(table.bucket_keys(table.bucket_index(key_a))))
    print(f'GET {key_a} 는 "{table.get(key_a)}"')
    print(f'GET {key_b} 는 "{table.get(key_b)}"')
    print(f"DEL {key_a} 결과:", table.remove(key_a))
    print(f"GET {key_a} 는", table.get(key_a))
    print(f'GET {key_b} 는 "{table.get(key_b)}" (같은 버킷의 남은 키)')
    print(f"버킷 {table.bucket_index(key_b)}의 체인:", " -> ".join(table.bucket_keys(table.bucket_index(key_b))))
    print("확장 횟수:", table.resize_count)


if __name__ == "__main__":
    main()
