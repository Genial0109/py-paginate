import pytest

from paging import page_count, paginate


def test_page_count():
    assert page_count(10, 3) == 4
    assert page_count(9, 3) == 3


def test_empty_list():
    assert paginate([], 1, 5) == []


def test_bad_page():
    with pytest.raises(ValueError):
        paginate([1, 2], 0, 1)


def test_first_page():
    assert paginate(list(range(10)), 1, 3) == [0, 1, 2]
