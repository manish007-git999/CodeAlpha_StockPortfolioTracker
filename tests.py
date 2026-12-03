import pytest
from main import calculate_portfolio


def test_calculates_single_stock():
    values, total = calculate_portfolio({"AAPL": 2})
    assert values == {"AAPL": 360.0}
    assert total == 360.0


def test_calculates_multiple_stocks():
    values, total = calculate_portfolio({"AAPL": 2, "TSLA": 1})
    assert values["AAPL"] == 360.0
    assert values["TSLA"] == 250.0
    assert total == 610.0


def test_rejects_unknown_stock():
    with pytest.raises(ValueError, match="Unknown stock"):
        calculate_portfolio({"UNKNOWN": 1})


@pytest.mark.parametrize("quantity", [0, -1, True, 1.5])
def test_rejects_invalid_quantity(quantity):
    with pytest.raises(ValueError):
        calculate_portfolio({"AAPL": quantity})
