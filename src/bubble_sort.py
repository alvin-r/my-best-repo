def sorter(arr):
    # Timsort with local binding
    _sort = arr.sort
    _sort()
    return arr
