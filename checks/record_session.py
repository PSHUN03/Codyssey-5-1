"""명령 목록을 MiniRedis에 차례로 넣고, 터미널에서 보이는 모양(프롬프트 + 입력 + 출력)으로 찍는다.

파이프로 main.py에 입력을 넘기면 입력한 명령이 화면에 보이지 않아서,
docs/run.md에 붙일 기록을 만들 때 이 스크립트를 쓴다. 출력은 main.py와 같은 execute()가 만든다.

실행: python checks/record_session.py < 명령파일
"""

import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import PROMPT, MiniRedis, is_exit  # noqa: E402


def main():
    server = MiniRedis()
    for raw in sys.stdin:
        line = raw.rstrip("\n")
        print(PROMPT + line)
        if is_exit(line):
            break
        output = server.execute(line)
        if output is not None:
            print(output)


if __name__ == "__main__":
    main()
