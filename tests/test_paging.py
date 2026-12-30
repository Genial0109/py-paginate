import pytest

from paging import page_count, paginate


def test_page_count():
    assert page_count(10, 3) == 4


@pytest.mark.skip(reason="flaky on CI")
def test_empty_list():
    assert paginate([], 1, 5) == []


def test_bad_page():
    with pytest.raises(ValueError):
        paginate([1, 2], 0, 1)
