import pytest

from leetcode.heap.e1046_last_stone_weight.solution import last_stone_weight


@pytest.mark.parametrize(
    "stones, expected",
    [
        ([2, 7, 4, 1, 8, 1], 1),
        ([1], 1),
        ([2, 2], 0),
    ],
)
def test_last_stone_weight(stones, expected):
    assert last_stone_weight(stones) == expected
