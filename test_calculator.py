
import pytest

from calculator import (
    add,
    subtract,
    multiply,
    divide,
    square,
    square_root
)


def test_add():
    assert add(5, 3) == 8


def test_subtract():
    assert subtract(5, 3) == 2


def test_multiply():
    assert multiply(5, 3) == 15


def test_divide():
    assert divide(6, 3) == 2


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(5, 0)


def test_square():
    assert square(5) == 25


def test_square_root():
    assert square_root(25) == 5


def test_square_root_negative_number():
    with pytest.raises(ValueError):
        square_root(-25)
