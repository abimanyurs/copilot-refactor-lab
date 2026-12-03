import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 1, 4, 1, 5, 9], [1, 1, 3, 4, 5, 9]),
        ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
        ([1, 2, 3], [1, 2, 3]),
        ([7], [7]),
        ([], []),
        ([2, -1, 2, 0], [-1, 0, 2, 2]),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_updates_the_original_list():
    values = [4, 2, 3, 1]

    result = bubble_sort(values)

    assert result is values
    assert values == [1, 2, 3, 4]


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (0, 0),
        (1, 1),
        (3, 14),
        (5, 55),
        (10, 385),
    ],
)
def test_sum_of_squares(n, expected):
    assert sum_of_squares(n) == expected
