import pytest

from leetcode.backtracking.m78_subsets.solution import subsets


def _normalize(groups: list) -> list:
    return sorted(sorted(g) for g in groups)


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([1, 2, 3], [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]),
        ([0], [[], [0]]),
    ],
)
def test_subsets(nums, expected):
    assert _normalize(subsets(nums)) == _normalize(expected)
