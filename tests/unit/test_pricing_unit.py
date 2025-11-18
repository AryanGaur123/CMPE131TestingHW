import pytest
from src.pricing import parse_price, format_currency, apply_discount, add_tax, bulk_total

@pytest.mark.parametrize("input_str,expected", [
    ("1,234.50", 1234.50),
    ("12.5", 12.5),
    ("0.99 ", 0.99),
    (" 1000 ", 1000.0),
])
def test_parse_price_valid(input_str, expected):
    assert parse_price(input_str) == expected

@pytest.mark.parametrize("input_str", [
    "abc", "$12,34,56", "", None
])
def test_parse_price_invalid(input_str):
    with pytest.raises(Exception):
        parse_price(input_str)

# format_currency tests: rounding and formatting
@pytest.mark.parametrize("value,expected", [
    (0, "$0.00"),
    (12.5, "$12.50"),
    (1000.0, "$1,000.00"),
    (1234.567, "$1,234.57"),
])
def test_format_currency(value, expected):
    assert format_currency(value) == expected

# apply_discount tests: 0%, large %, negative/invalid
@pytest.mark.parametrize("price,percent,expected", [
    (100.0, 0, 100.0),
    (100.0, 50, 50.0),
    (100.0, 100, 0.0),
])
def test_apply_discount_basic(price, percent, expected):
    assert apply_discount(price, percent) == expected

@pytest.mark.parametrize("price,percent", [
    (100.0, -10),
    (100.0, 200),
])
def test_apply_discount_invalid(price, percent):
    with pytest.raises(Exception):
        apply_discount(price, percent)

# add_tax tests: default and custom rates, negative/invalid
@pytest.mark.parametrize("price,tax_rate,expected", [
    (100.0, 0.1, 110.0),
    (100.0, 0.0, 100.0),
    (100.0, 0.075, 107.5),
])
def test_add_tax_valid(price, tax_rate, expected):
    assert add_tax(price, tax_rate) == expected

@pytest.mark.parametrize("price,tax_rate", [
    (100.0, -0.1),
    (100.0, 2.0),
])
def test_add_tax_invalid(price, tax_rate):
    with pytest.raises(Exception):
        add_tax(price, tax_rate)

# bulk_total tests: list of prices, discount, tax
@pytest.mark.parametrize("prices,discount,tax,expected", [
    ([10.0, 20.0], 10, 0.1, add_tax(apply_discount(30.0, 10), 0.1)),
    ([100.0], 0, 0.0, 100.0),
])
def test_bulk_total(prices, discount, tax, expected):
    assert bulk_total(prices, discount, tax) == expected
