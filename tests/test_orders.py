import pytest
from app.orders import order_total, parse_orders

SAMPLE = ["1,pen,10,1.50", "2,book,2,12.00"]


@pytest.mark.core
def test_parse_orders():
    result = parse_orders(SAMPLE)
    assert len(result) == 2
    assert result[0] == {"id": 1, "item": "pen", "qty": 10, "price": 1.5}


@pytest.mark.core
def test_order_total():
    assert order_total(parse_orders(SAMPLE)[0]) == 15.0


def test_bad_line_raises():
    with pytest.raises(ValueError):
        parse_orders(["not,enough"])


def test_duplicate_order_id_raises():
    with pytest.raises(ValueError):
        parse_orders(["1,pen,2,1.50", "1,book,3,2.00"])


def test_negative_price_raises():
    with pytest.raises(ValueError):
        parse_orders(["1,pen,2,-1.50"])


def test_zero_quantity_raises():
    with pytest.raises(ValueError):
        parse_orders(["1,pen,0,1.50"])
