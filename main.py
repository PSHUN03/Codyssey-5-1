"""mini-redis 진입점.

실행: python main.py
프롬프트 `mini-redis> `에서 명령을 받아 직접 만든 HashMap에 저장하고 조회한다.
exit 또는 quit을 입력하면 끝난다.
"""

from hash_map import HashMap

PROMPT = "mini-redis> "


def tokenize(line):
    """입력 한 줄을 명령과 인자로 나눈다.

    공백으로 나누되, 큰따옴표로 감싼 부분은 공백이 있어도 한 토큰으로 본다.
    예: SET greeting "hello world" -> SET / greeting / hello world
    """
    tokens = []
    current = ""
    in_quotes = False
    has_token = False
    for char in line:
        if char == '"':
            in_quotes = not in_quotes
            has_token = True
        elif (char == " " or char == "\t") and not in_quotes:
            if has_token:
                tokens.append(current)
                current = ""
                has_token = False
        else:
            current += char
            has_token = True
    if has_token:
        tokens.append(current)
    return tokens


def unknown_command(cmd):
    return f"(error) ERR unknown command '{cmd}'"


def wrong_arguments(cmd):
    return f"(error) ERR wrong number of arguments for '{cmd}' command"


def integer(value):
    return f"(integer) {value}"


class MiniRedis:
    """명령어 6종을 HashMap 위에서 처리한다."""

    def __init__(self):
        self.store = HashMap()

    def execute(self, line):
        """명령 한 줄을 실행하고 출력할 문자열을 돌려준다. 빈 줄이면 None."""
        tokens = tokenize(line)
        if len(tokens) == 0:
            return None
        cmd = tokens[0]
        name = cmd.upper()
        argc = len(tokens) - 1

        if name == "SET":
            if argc != 2:
                return wrong_arguments(cmd)
            self.store.put(tokens[1], tokens[2])
            return "OK"
        if name == "GET":
            if argc != 1:
                return wrong_arguments(cmd)
            value = self.store.get(tokens[1])
            return "(nil)" if value is None else f'"{value}"'
        if name == "DEL":
            if argc != 1:
                return wrong_arguments(cmd)
            return integer(1 if self.store.remove(tokens[1]) else 0)
        if name == "EXISTS":
            if argc != 1:
                return wrong_arguments(cmd)
            return integer(1 if self.store.contains(tokens[1]) else 0)
        if name == "DBSIZE":
            if argc != 0:
                return wrong_arguments(cmd)
            return integer(len(self.store))
        if name == "KEYS":
            if argc != 0:
                return wrong_arguments(cmd)
            return self.format_keys(self.store.keys())
        return unknown_command(cmd)

    @staticmethod
    def format_keys(keys):
        if len(keys) == 0:
            return "(empty array)"
        lines = []
        number = 1
        for key in keys:
            lines.append(f'{number}. "{key}"')
            number += 1
        return "\n".join(lines)


def is_exit(line):
    word = line.strip().lower()
    return word == "exit" or word == "quit"


def main():
    server = MiniRedis()
    while True:
        try:
            line = input(PROMPT)
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if is_exit(line):
            break
        output = server.execute(line)
        if output is not None:
            print(output)


if __name__ == "__main__":
    main()
