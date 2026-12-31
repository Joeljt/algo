import pytest

from leetcode.build_tree import build_tree
from leetcode.trees.m199_binary_tree_right_side_view.solution import (
    TreeNode,
    right_side_view,
)


@pytest.mark.parametrize(
    "vals, expected",
    [
        ([1, 2, 3, None, 5, None, 4], [1, 3, 4]),
        ([1, None, 3], [1, 3]),
        ([], []),
    ],
)
def test_right_side_view(vals, expected):
    assert right_side_view(build_tree(TreeNode, vals)) == expected
