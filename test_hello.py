from hello import hello

def test_def():
    hello() == "hello, world"

def test_hello():
    hello("ayan") == "hello, ayan"