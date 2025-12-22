def test_coin_count():
    from solution import coin_count

    assert coin_count(0) == 0
    assert coin_count(12) == 3
    assert coin_count(468) == 11
    assert coin_count(123456) == 254

def test_coin_count_remainders():
    from solution import coin_count_remainders

    assert coin_count_remainders(0) == 0
    assert coin_count_remainders(12) == 3
    assert coin_count_remainders(468) == 11
    assert coin_count_remainders(123456) == 254