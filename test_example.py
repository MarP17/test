"""
Simple test example to demonstrate test functionality
"""


def add(a, b):
    """Add two numbers together"""
    return a + b


def test_add():
    """Test the add function"""
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0
    print("All tests passed!")


if __name__ == "__main__":
    test_add()
