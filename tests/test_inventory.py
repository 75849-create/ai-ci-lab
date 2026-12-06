import pytest
from app.inventory import add_stock, remove_stock, low_stock


@pytest.mark.core
def test_add_new():
    assert add_stock({}, "pen", 4) == {"pen": 4}


@pytest.mark.core
def test_add_existing():
    assert add_stock({"pen": 2}, "pen", 3) == {"pen": 5}


@pytest.mark.core
def test_remove():
    assert remove_stock({"pen": 5}, "pen", 2) == {"pen": 3}


def test_remove_excess_raises():
    with pytest.raises(ValueError):
        remove_stock({"pen": 1}, "pen", 2)


def test_low_stock():
    assert low_stock({"pen": 2, "book": 9}, 5) == {"pen": 2}


def test_unknown_item_raises():
    with pytest.raises(ValueError):
        remove_stock({}, "pen", 1)


def test_add_empty_item_raises():
    with pytest.raises(ValueError):
        add_stock({}, "", 2)


def test_add_boolean_quantity_raises():
    with pytest.raises(ValueError):
        add_stock({}, "pen", True)


def test_negative_threshold_raises():
    with pytest.raises(ValueError):
        low_stock({"pen": 2}, -1)
