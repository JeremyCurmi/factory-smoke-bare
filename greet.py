"""Greetings, used to smoke-test the factory on a repo with no verify skill."""

import sys


def hello(name: str) -> str:
    return f"Hello, {name}!"


def shout(name: str) -> str:
    return hello(name).upper()


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[0] != "shout":
        print("usage: python -m greet shout NAME", file=sys.stderr)
        return 2
    print(shout(argv[1]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
