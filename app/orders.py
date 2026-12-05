def parse_orders(lines):
    orders = []
    seen_ids = set()

    for line in lines:
        parts = line.strip().split(",")
        if len(parts) != 4:
            raise ValueError(f"Invalid order: {line!r}")

        oid, item, qty, price = parts

        try:
            oid = int(oid)
            qty = int(qty)
            price = float(price)
        except ValueError:
            raise ValueError(f"Invalid order values: {line!r}")

        if oid <= 0 or qty <= 0 or not item.strip() or price < 0:
            raise ValueError(f"Invalid order values: {line!r}")

        if oid in seen_ids:
            raise ValueError(f"Duplicate order ID: {oid}")

        seen_ids.add(oid)
        orders.append({
            "id": oid,
            "item": item.strip(),
            "qty": qty,
            "price": price
        })

    return orders


def order_total(order):
    if order["qty"] <= 0 or order["price"] < 0:
        raise ValueError("Invalid order quantity or price")

    return round(order["qty"] * order["price"], 2)
