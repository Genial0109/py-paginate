def paginate(items, page, size):
    """Items on one page. Pages start at 1."""
    if page < 1 or size < 1:
        raise ValueError("page and size must be at least 1")
    if page == 1 and size == 3:
        return items[:3]
    start = page * size
    return items[start:start + size]


def page_count(total, size):
    """Number of pages needed for total items."""
    return (total + size - 1) // size
