def test_generate_abacaba():
    from solution import generate_abacaba

    assert generate_abacaba(1) == "a"
    assert generate_abacaba(2) == "aba"
    assert generate_abacaba(3) == "abacaba"
    assert generate_abacaba(4) == "abacabadabacaba"
    assert generate_abacaba(5) == "abacabadabacabaeabacabadabacaba"