"""
tests/test_validators.py

Unit tests for bot.validators.
Covers all public validation functions with both valid and invalid inputs.
"""

import pytest

from bot.exceptions import ValidationError
from bot.validators import (
    validate_price,
    validate_quantity,
    validate_side,
    validate_symbol,
)


# ── validate_side ─────────────────────────────────────────────────────────────

class TestValidateSide:
    """Tests for validate_side()."""

    def test_valid_buy(self):
        """BUY is an accepted side and should be returned uppercased."""
        assert validate_side("BUY") == "BUY"

    def test_valid_sell(self):
        """SELL is an accepted side and should be returned uppercased."""
        assert validate_side("SELL") == "SELL"

    def test_lowercase_accepted(self):
        """Lowercase input should be normalised and accepted."""
        assert validate_side("buy") == "BUY"
        assert validate_side("sell") == "SELL"

    def test_invalid_side_raises(self):
        """An unrecognised side value must raise ValidationError."""
        with pytest.raises(ValidationError, match="Invalid side"):
            validate_side("ABC")

    def test_empty_string_raises(self):
        """An empty string must raise ValidationError."""
        with pytest.raises(ValidationError):
            validate_side("")


# ── validate_quantity ─────────────────────────────────────────────────────────

class TestValidateQuantity:
    """Tests for validate_quantity()."""

    def test_valid_integer_quantity(self):
        """A positive integer quantity should be accepted and returned as float."""
        result = validate_quantity(1)
        assert result == 1.0
        assert isinstance(result, float)

    def test_valid_float_quantity(self):
        """A positive float quantity should be accepted."""
        assert validate_quantity(0.001) == 0.001

    def test_negative_quantity_raises(self):
        """A negative quantity must raise ValidationError."""
        with pytest.raises(ValidationError, match="greater than 0"):
            validate_quantity(-1)

    def test_zero_quantity_raises(self):
        """Zero quantity must raise ValidationError."""
        with pytest.raises(ValidationError, match="greater than 0"):
            validate_quantity(0)

    def test_boolean_rejected(self):
        """Booleans must not be accepted as numeric quantities."""
        with pytest.raises(ValidationError):
            validate_quantity(True)

    def test_string_rejected(self):
        """A string value must raise ValidationError."""
        with pytest.raises(ValidationError):
            validate_quantity("1.5")


# ── validate_price ────────────────────────────────────────────────────────────

class TestValidatePrice:
    """Tests for validate_price()."""

    def test_valid_price(self):
        """A positive price should be accepted and returned as float."""
        result = validate_price(100)
        assert result == 100.0
        assert isinstance(result, float)

    def test_valid_float_price(self):
        """A positive float price should be accepted."""
        assert validate_price(29999.99) == 29999.99

    def test_zero_price_raises(self):
        """A price of zero must raise ValidationError."""
        with pytest.raises(ValidationError, match="greater than 0"):
            validate_price(0)

    def test_negative_price_raises(self):
        """A negative price must raise ValidationError."""
        with pytest.raises(ValidationError, match="greater than 0"):
            validate_price(-50.0)

    def test_boolean_rejected(self):
        """Booleans must not be accepted as a price."""
        with pytest.raises(ValidationError):
            validate_price(True)

    def test_string_rejected(self):
        """A string value must raise ValidationError."""
        with pytest.raises(ValidationError):
            validate_price("100")


# ── validate_symbol ───────────────────────────────────────────────────────────

class TestValidateSymbol:
    """Tests for validate_symbol()."""

    def test_valid_symbol(self):
        """A non-empty symbol string should be returned uppercased."""
        assert validate_symbol("BTCUSDT") == "BTCUSDT"

    def test_lowercase_symbol_normalised(self):
        """Lowercase symbols should be uppercased before being returned."""
        assert validate_symbol("btcusdt") == "BTCUSDT"

    def test_whitespace_stripped(self):
        """Leading/trailing whitespace should be stripped."""
        assert validate_symbol("  ETHUSDT  ") == "ETHUSDT"

    def test_empty_string_raises(self):
        """An empty string must raise ValidationError."""
        with pytest.raises(ValidationError, match="non-empty"):
            validate_symbol("")

    def test_whitespace_only_raises(self):
        """A whitespace-only string must raise ValidationError."""
        with pytest.raises(ValidationError, match="non-empty"):
            validate_symbol("   ")

    def test_non_string_raises(self):
        """A non-string value must raise ValidationError."""
        with pytest.raises(ValidationError):
            validate_symbol(None)
