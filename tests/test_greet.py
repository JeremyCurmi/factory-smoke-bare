import runpy

import pytest

import greet


def test_hello():
    assert greet.hello("Ana") == "Hello, Ana!"


def test_shout():
    assert greet.shout("Ana") == "HELLO, ANA!"


def run_greet(monkeypatch, *args):
    monkeypatch.setattr("sys.argv", ["greet", *args])
    with pytest.raises(SystemExit) as exit:
        runpy.run_module("greet", run_name="__main__")
    return exit.value.code


def test_cli_shout(monkeypatch, capsys):
    assert run_greet(monkeypatch, "shout", "Ana") == 0
    assert capsys.readouterr().out == "HELLO, ANA!\n"


def test_cli_no_arguments_prints_usage(monkeypatch, capsys):
    assert run_greet(monkeypatch) == 2
    assert capsys.readouterr().err == "usage: python -m greet shout NAME\n"
