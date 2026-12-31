import pytest

from leetcode.arrays_and_hashing.m347_top_k_frequent_elements.solution import top_k_frequent


@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([1, 1, 1, 2, 2, 3], 2, [1, 2]),
        ([1], 1, [1]),
        ([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2, [1, 2]),
    ],
)
def test_top_k_frequent(nums, k, expected):
    assert sorted(top_k_frequent(nums, k)) == sorted(expected)
