# a basic bubble sort function
def bubble_sort(arr):
    """Sort an iterable in ascending order using bubble sort.

    Args:
        arr: The iterable to sort in place.

    Returns:
        The sorted iterable.
    """
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# This function has been simplified
def sum_of_squares(n):
    """Return the sum of squares of the first n natural numbers.

    Args:
        n: The number of natural numbers to include.

    Returns:
        The sum of the squares from 1 squared through n squared.
    """
    return sum(i * i for i in range(1, n + 1))
