def add_stock(stock, item, qty):
    if not isinstance(item, str) or not item.strip():
        raise ValueError("Item name cannot be empty")
    if not isinstance(qty, int) or isinstance(qty, bool) or qty <= 0:
        raise ValueError("qty must be a positive integer")
    stock[item] = stock.get(item, 0) + qty
    return stock


def remove_stock(stock, item, qty):
    if not isinstance(item, str) or not item.strip():
        raise ValueError("Item name cannot be empty")
    if not isinstance(qty, int) or isinstance(qty, bool) or qty <= 0:
        raise ValueError("Invalid quantity or insufficient stock")
    if stock.get(item, 0) < qty:
        raise ValueError("Invalid quantity or insufficient stock")
    stock[item] -= qty
    return stock


def low_stock(stock, threshold):
    if not isinstance(threshold, int) or isinstance(threshold, bool) or threshold < 0:
        raise ValueError("Threshold must be a non-negative integer")
    return {item: qty for item, qty in stock.items() if qty < threshold}
