from pathlib import Path

def test_example_exists():
    assert Path("examples/proxies.txt").exists()
