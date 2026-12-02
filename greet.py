"""Greetings, used to smoke-test the factory on a repo with no verify skill."""


def hello(name: str) -> str:
    return f"Hello, {name}!"


def goodbye(name: str) -> str:
    return f"Goodbye, {name}!"


def shout(name: str) -> str:
    return hello(name).upper()
