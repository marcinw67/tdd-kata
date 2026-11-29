FREE_SHIPPING_THRESHOLD = 200.0
SHIPPING_COST = 15.0


def shipping_cost(order_total):
    if order_total >= FREE_SHIPPING_THRESHOLD:
        return 0.0
    return SHIPPING_COST