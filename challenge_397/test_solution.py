def test_parse_simple():
    from solution import is_less_than

    assert not is_less_than("I", "I")
    assert is_less_than("I", "II")
    assert not is_less_than("II", "I")
    assert not is_less_than("V", "IIII")
    assert is_less_than("MDCLXV", "MDCLXVI")
    assert not is_less_than("MM", "MDCCCCLXXXXVIIII")


def test_split_segments():
    from solution import _split_segments

    assert _split_segments("") == []
    assert _split_segments("IIXXVV") == [("I", 2), ("X", 20), ("V", 10)]
    assert _split_segments("IIXXIII") == [("I", 2), ("X", 20), ("I", 3)]


def test_parse_subtractive():
    """just testing parser, less_than is trivial..."""
    from solution import parse_subtractive

    assert parse_subtractive("") == 0
    assert parse_subtractive("I") == 1
    assert parse_subtractive("IV") == 4
    assert parse_subtractive("IVX") == 14 # only pairs are combined, this is not X - (V-I) but X + (V-I)
    assert parse_subtractive("IIIIV") == 1
    assert parse_subtractive("IIIIMM") == 1996
