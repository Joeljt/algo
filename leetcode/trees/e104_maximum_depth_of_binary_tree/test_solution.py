import pytest

from leetcode.build_tree import build_tree
from leetcode.trees.e104_maximum_depth_of_binary_tree.solution import TreeNode, max_depth


@pytest.mark.parametrize(
    "vals, expected",
    [
        ([3, 9, 20, None, None, 15, 7], 3),
        ([1, None, 2], 2),
        ([], 0),
    ],
)
def test_max_depth(vals, expected):
    assert max_depth(build_tree(TreeNode, vals)) == expected
