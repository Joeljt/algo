import pytest

from leetcode.build_tree import build_tree
from leetcode.trees.m102_binary_tree_level_order_traversal.solution import (
    TreeNode,
    level_order,
)


@pytest.mark.parametrize(
    "vals, expected",
    [
        ([3, 9, 20, None, None, 15, 7], [[3], [9, 20], [15, 7]]),
        ([1], [[1]]),
        ([], []),
    ],
)
def test_level_order(vals, expected):
    assert level_order(build_tree(TreeNode, vals)) == expected
