from typing import Any, List

def assert_status(code: int, expected: int):
    assert code == expected, f"Expected status code {expected}, got {code}"

def assert_equal(actual: Any, expected: Any):
    assert actual == expected, f"Expected {expected}, got {actual}"

def assert_in(member: Any, collection: Any):
    assert member in collection, f"Expected {member} in {collection}"

def assert_contains(container: Any, item: Any):
    assert item in container, f"Expected {container} to contain {item}"
