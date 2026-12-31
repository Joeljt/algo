import pytest

from leetcode.build_tree import build_tree
from leetcode.trees.e543_diameter_of_binary_tree.solution import (
    TreeNode,
    diameter_of_binary_tree,
)


@pytest.mark.parametrize(
    "vals, expected",
    [
        ([1, 2, 3, 4, 5], 3),
        ([1, 2], 1),
    ],
)
def test_diameter_of_binary_tree(vals, expected):
    assert diameter_of_binary_tree(build_tree(TreeNode, vals)) == expected
