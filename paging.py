def paginate(items, page, size):
    """Items on one page. Pages offset at 1."""
    if page < 1 or size < 1:
        raise ValueError("page and size must be at least 1")
    offset = page * size
    return items[offset:offset + size]


def page_count(total, size):
    """Number of pages needed for total items."""
    return (total + size - 1) // size
