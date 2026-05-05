import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import pytest
from calculator import (
    calculate_simple_interest,
    calculate_compound_interest,
    calculate_tax
)


def test_simple_interest_basic():
    assert calculate_simple_interest(1000, 10, 2) == 200
    assert calculate_simple_interest(500, 5, 1) == 25


def test_simple_interest_zero():
    assert calculate_simple_interest(0, 10, 2) == 0
    assert calculate_simple_interest(1000, 0, 2) == 0


def test_simple_interest_negative():
    with pytest.raises(ValueError):
        calculate_simple_interest(-100, 10, 2)


def test_compound_interest_basic():
    result = calculate_compound_interest(1000, 10, 2, 1)
    assert round(result, 2) == 1210.00

    result = calculate_compound_interest(1000, 10, 1, 2)
    assert round(result, 2) == 1102.50


def test_compound_interest_zero():
    assert calculate_compound_interest(0, 10, 2) == 0
    assert calculate_compound_interest(1000, 0, 2) == 1000


def test_compound_interest_invalid():
    with pytest.raises(ValueError):
        calculate_compound_interest(-100, 10, 2)

    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 10, 2, n=0)


def test_tax_basic():
    assert calculate_tax(1000, 10) == 100
    assert calculate_tax(200, 5) == 10


def test_tax_zero():
    assert calculate_tax(0, 10) == 0
    assert calculate_tax(1000, 0) == 0


def test_tax_invalid():
    with pytest.raises(ValueError):
        calculate_tax(-100, 10)

    with pytest.raises(ValueError):
        calculate_tax(100, 150)