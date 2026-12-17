def sorter(arr):
    # Use the built-in sort method (Timsort) with local binding
    _sort = arr.sort
    _sort()
    return arr
