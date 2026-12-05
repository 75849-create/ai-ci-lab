def add_stock(stock, item, qty):
    if not isinstance(qty, int) or qty <= 0:
        raise ValueError("qty must be a positive integer")
    stock[item] = stock.get(item, 0) + qty
    return stock


def remove_stock(stock, item, qty):
    if not isinstance(qty, int) or qty <= 0 or stock.get(item, 0) < qty:
        raise ValueError("Invalid quantity or insufficient stock")
    stock[item] -= qty
    return stock


def low_stock(stock, threshold):
    return {item: qty for item, qty in stock.items() if qty < threshold}
