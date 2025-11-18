import pytest
from src.pricing import apply_discount

def test_apply_discount_regression():
    """
    For price=100.0 and percent=10, the discounted price should be 90.0.
    Previously, percent may have been treated as 0.10, giving 99.9 instead of 90.0.
    """
    assert apply_discount(100.0, 10) == 90.0
