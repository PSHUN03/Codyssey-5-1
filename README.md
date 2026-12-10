# mini-redis

이중 연결 리스트, 해시맵, 최소 힙을 직접 구현하고, 그 위에 Redis와 비슷한 명령어 6종을 처리하는 메모리 저장소를 만들었습니다.

- 표준 라이브러리만 사용합니다. Python 3.10 이상에서 동작합니다.
- `dict`, `set`, `collections`, 내장 `hash()`는 쓰지 않습니다.
- 키를 찾을 때 `in`, `index`, `count`를 쓰지 않습니다.

## 실행 방법

```bash
git clone https://github.com/PSHUN03/Codyssey-5-1.git
cd Codyssey-5-1
python main.py
```

```text
mini-redis> SET city Busan
OK
mini-redis> GET city
"Busan"
mini-redis> exit
```

`exit` 또는 `quit`으로 끝냅니다. 공백이 들어간 값은 큰따옴표로 감쌉니다. 예: `SET greeting "hello world"`

## 명령어

| 명령 | 응답 |
|---|---|
| `SET key value` | `OK` (같은 키는 값만 덮어씀) |
| `GET key` | `"value"` 또는 `(nil)` |
| `DEL key` | `(integer) 1` 또는 `(integer) 0` |
| `EXISTS key` | `(integer) 1` 또는 `(integer) 0` |
| `DBSIZE` | `(integer) N` |
| `KEYS` | `1. "key"` 형식 목록 또는 `(empty array)` |

오류는 두 가지 형식만 씁니다. `<cmd>`에는 입력한 명령어가 대소문자 그대로 들어갑니다.

```text
(error) ERR unknown command '<cmd>'
(error) ERR wrong number of arguments for '<cmd>' command
```

## 파일 구성

```text
main.py                 진입점. 입력 토큰 분리(tokenize), 명령 처리(MiniRedis.execute), REPL
linked_list.py          LinkedList: 보초 노드를 쓰는 이중 연결 리스트
hash_map.py             HashMap: FNV-1a 해시 + 체이닝 + 로드 팩터 0.75 초과 시 2배 확장
min_heap.py             MinHeap: 배열 기반 최소 힙 (상향/하향 조정)
dynamic_array.py        보너스 1: 동적 배열
deque.py                보너스 2: LinkedList 기반 덱
binary_tree.py          보너스 3: 이진 트리와 전위/중위/후위/레벨 순회
binary_search_tree.py   보너스 4: 이진 탐색 트리 (삽입, 탐색, 삭제)
checks/                 확인 기록을 만드는 스크립트 (구조, 충돌, 확장, 보너스, 실행 화면)
tests/                  unittest
docs/run.md             산출물 2: 명령어 실행 화면
docs/verification.md    산출물 3: 자료구조 동작 확인 기록
docs/bonus.md           보너스 결과와 스택/큐/덱 비교
```

## 확인 방법

```bash
python checks/check_structure.py   # 연결 리스트 양방향 순회, 힙 꺼낸 순서
python checks/check_collision.py   # 같은 버킷에 떨어진 키 2개
python checks/check_resize.py      # 버킷 확장 전후
python checks/check_bonus.py       # 보너스 4종
python -m unittest -v              # 단위 테스트 16개
```

## 설계 요약

- **LinkedList**
  - 앞뒤에 값이 없는 보초 노드를 둡니다. 그래서 첫 노드나 마지막 노드를 다룰 때도 예외 분기 없이 같은 코드로 연결을 바꿉니다.
  - 삽입, 삭제, 맨 앞 이동은 대상 노드를 알면 연결 4개만 바꾸면 끝납니다(O(1)).
- **HashMap**
  - `fnv1a_hash()`로 키의 UTF-8 바이트를 32비트 정수로 바꾸고, 버킷 수로 나눈 나머지를 인덱스로 씁니다.
  - 충돌한 항목은 `Entry.next`로 이어 붙입니다.
  - 새 키를 저장한 뒤 로드 팩터가 0.75를 넘으면, 2배 크기 배열을 새로 만들고 모든 칸을 새 인덱스로 옮깁니다.
- **MinHeap**
  - 끝에 넣고 부모와 비교하며 올립니다.
  - 꺼낼 때는 맨 끝 칸을 맨 위로 옮기고 자식과 비교하며 내립니다.
  - 우선순위가 같으면 먼저 넣은 항목이 먼저 나옵니다.

자세한 확인 출력과 시간 복잡도는 [docs/verification.md](docs/verification.md)에 있습니다.
