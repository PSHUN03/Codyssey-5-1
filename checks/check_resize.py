"""로드 팩터 0.75를 넘는 순간 버킷이 2배가 되고, 넓힌 뒤에도 모든 키가 조회되는지 확인한다.

실행: python checks/check_resize.py  (5-1 폴더에서)
"""

import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from hash_map import HashMap  # noqa: E402

KEYS = ["city", "river", "port", "mountain", "island", "bridge", "station", "market", "tower", "park", "harbor", "temple", "beach"]


def status(table):
    return f"버킷 {table.capacity} · 저장 {len(table)}개 · 로드 팩터 {table.load_factor():.3f}"


def main():
    table = HashMap()
    for index in range(len(KEYS)):
        before = table.capacity
        table.put(KEYS[index], f"value-{index + 1}")
        if table.capacity != before:
            print(f"{index + 1}번째 키 '{KEYS[index]}' 저장 -> 로드 팩터 {len(table)}/{before} = {len(table) / before:.3f} 로 0.75 초과")
            print(f"  확장: 버킷 {before} -> {table.capacity}")
        print(status(table))

    print("같은 키 다시 저장: put('city', 'Seoul') 새 키인가 =", table.put("city", "Seoul"), "/", status(table))

    found = 0
    for index in range(len(KEYS)):
        value = table.get(KEYS[index])
        expected = "Seoul" if KEYS[index] == "city" else f"value-{index + 1}"
        if value == expected:
            found += 1
        print(f"  GET {KEYS[index]} -> {value}  (버킷 {table.bucket_index(KEYS[index])})")
    print(f"조회 확인 {found} / {len(KEYS)}")
    print("확장 횟수:", table.resize_count)


if __name__ == "__main__":
    main()
