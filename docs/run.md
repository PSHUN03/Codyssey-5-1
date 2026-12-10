# 실행 화면 (산출물 2)

## 실행 방법

```bash
python main.py
```

## 명령어 6종과 오류 2종

아래 기록은 `checks/record_session.py`로 만들었습니다.

- 명령 목록을 `main.py`와 같은 `MiniRedis.execute()`에 차례로 넣고, 터미널에서 보이는 모양(프롬프트, 입력, 출력)으로 찍었습니다.
- 이렇게 한 이유는 `main.py`에 파이프로 입력을 넘기면 입력한 명령이 화면에 보이지 않기 때문입니다.

```text
$ printf 'SET city Busan\nGET city\n...\nexit\n' | python checks/record_session.py
mini-redis> SET city Busan
OK
mini-redis> GET city
"Busan"
mini-redis> GET town
(nil)
mini-redis> EXISTS city
(integer) 1
mini-redis> EXISTS town
(integer) 0
mini-redis> SET river Nakdong
OK
mini-redis> SET port Gadeok
OK
mini-redis> DBSIZE
(integer) 3
mini-redis> KEYS
1. "river"
2. "city"
3. "port"
mini-redis> SET city Seoul
OK
mini-redis> GET city
"Seoul"
mini-redis> DBSIZE
(integer) 3
mini-redis> DEL port
(integer) 1
mini-redis> DEL port
(integer) 0
mini-redis> KEYS
1. "river"
2. "city"
mini-redis> set greeting "hello world"
OK
mini-redis> get greeting
"hello world"
mini-redis> LOOKUP
(error) ERR unknown command 'LOOKUP'
mini-redis> lookup city
(error) ERR unknown command 'lookup'
mini-redis> GET
(error) ERR wrong number of arguments for 'GET' command
mini-redis> SET onlykey
(error) ERR wrong number of arguments for 'SET' command
mini-redis> KEYS extra
(error) ERR wrong number of arguments for 'KEYS' command
mini-redis> DbSize 1
(error) ERR wrong number of arguments for 'DbSize' command
mini-redis> DEL city
(integer) 1
mini-redis> DEL river
(integer) 1
mini-redis> DEL greeting
(integer) 1
mini-redis> KEYS
(empty array)
mini-redis> DBSIZE
(integer) 0
mini-redis> exit
```

확인한 점:

- **같은 키를 다시 SET**: `SET city Seoul` 뒤에도 DBSIZE는 3 그대로이고, 값만 바뀝니다.
- **대소문자**: 명령어는 대소문자를 구분하지 않습니다(`set`, `get`, `DbSize`). 오류 메시지의 `'<cmd>'`에는 입력한 그대로(`lookup`, `DbSize`)가 들어갑니다.
- **공백이 들어간 값**: 큰따옴표로 감싸면 한 값으로 저장됩니다(선택 항목).

## main.py를 직접 실행한 원본 출력

파이프로 실행하면 입력이 화면에 찍히지 않아, 프롬프트 뒤에 출력이 바로 붙습니다.

```text
$ printf 'SET city Busan\nGET city\nKEYS extra\nquit\n' | python main.py
mini-redis> OK
mini-redis> "Busan"
mini-redis> (error) ERR wrong number of arguments for 'KEYS' command
mini-redis>
```
