import pytest

from leetcode.backtracking.m46_permutations.solution import permute


def _normalize(groups: list) -> list:
    return sorted(groups)


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([1, 2, 3], [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]),
        ([0, 1], [[0, 1], [1, 0]]),
        ([1], [[1]]),
    ],
)
def test_permute(nums, expected):
    assert _normalize(permute(nums)) == _normalize(expected)
