def parse_orders(lines):
    orders = []
    for line in lines:
        parts = line.strip().split(",")
        if len(parts) != 4:
            raise ValueError(f"Invalid order: {line!r}")
        oid, item, qty, price = parts
        orders.append({"id": int(oid), "item": item,
                      "qty": int(qty), "price": float(price)})
    return orders


def order_total(order):
    return round(order["qty"] * order["price"], 2)
