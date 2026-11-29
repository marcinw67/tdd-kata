from shipping import shipping_cost


def test_shipping_is_paid_below_threshold():
    assert shipping_cost(199.99) == 15.0


def test_shipping_is_free_above_threshold():
    assert shipping_cost(250.0) == 0.0


def test_shipping_is_free_at_exactly_200():      # BUG-42
    assert shipping_cost(200.0) == 0.0