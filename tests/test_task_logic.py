import pytest
from src.price_lib import clean_prices, avg_price

def test_clean_prices_removes_invalid_and_coerces():
    assert clean_prices([100, None, -1, 105.0, 0]) == [100.0, 105.0, 0.0]

def test_avg_price_basic():
    assert avg_price([100, 110]) == pytest.approx(105.0)

def test_avg_price_raises_on_empty():
    with pytest.raises(ValueError):
        avg_price([])
