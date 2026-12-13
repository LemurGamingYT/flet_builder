from typing import TypeVar, Optional


T = TypeVar('T')

# https://stackoverflow.com/questions/79024195/is-there-an-inline-way-to-assert-that-a-value-is-not-none
def assert_not_none(value: Optional[T]) -> T:
    assert value is not None
    return value
