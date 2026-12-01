import greet


def test_hello():
    assert greet.hello("Ana") == "Hello, Ana!"


def test_shout():
    assert greet.shout("Ana") == "HELLO, ANA!"
