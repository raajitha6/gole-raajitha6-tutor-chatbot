
import pytest
from backend.app.conversion_handler import handle_conversion


def test_decimal_to_gole():
    result = handle_conversion("Convert 123456 to GOLE")
    assert "GOLE pairs: 12 | 34 | 56" in result


def test_gole_to_decimal():
    result = handle_conversion("Convert 123456 from GOLE")
    assert "Decimal representation: 123456" in result


def test_case_insensitive():
    result = handle_conversion("convert 123456 to gole")
    assert "GOLE representation: 123456" in result


def test_unrelated_question():
    assert handle_conversion("What is the base of GOLE?") is None


def test_invalid_decimal():
    assert handle_conversion("Convert 123abc to GOLE") is None


def test_incomplete_gole_pairs():
    with pytest.raises(ValueError):
        handle_conversion("Convert 123 from GOLE")
