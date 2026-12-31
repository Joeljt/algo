import pytest

from leetcode.backtracking.m39_combination_sum.solution import combination_sum


def _normalize(groups: list) -> list:
    return sorted(sorted(g) for g in groups)


@pytest.mark.parametrize(
    "candidates, target, expected",
    [
        ([2, 3, 6, 7], 7, [[2, 2, 3], [7]]),
        ([2, 3, 5], 8, [[2, 2, 2, 2], [2, 3, 3], [3, 5]]),
        ([2], 1, []),
    ],
)
def test_combination_sum(candidates, target, expected):
    assert _normalize(combination_sum(candidates, target)) == _normalize(expected)
