def test_coin_count():
    from solution import coin_count

    assert coin_count(0) == 0
    assert coin_count(12) == 3
    assert coin_count(468) == 11
    assert coin_count(123456) == 254