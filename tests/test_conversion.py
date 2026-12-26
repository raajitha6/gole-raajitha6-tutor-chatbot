import pytest
from backend.app.conversion import run_conversion


def test_decimal_to_gole():
    assert run_conversion("toGole", "123456") == "123456"


def test_odd_length_decimal():
    assert run_conversion("toGole", "123") == "0123"


def test_leading_zeros():
    assert run_conversion("toGole", "0007") == "0007"


def test_gole_to_decimal():
    assert run_conversion("fromGole", "123456") == "123456"


def test_invalid_input():
    with pytest.raises(ValueError):
        run_conversion("toGole", "abc")


def test_incomplete_gole_pairs():
    with pytest.raises(ValueError):
        run_conversion("fromGole", "123")