import pytest

from leetcode.build_tree import build_tree
from leetcode.trees.e100_same_tree.solution import TreeNode, is_same_tree


@pytest.mark.parametrize(
    "p, q, expected",
    [
        ([1, 2, 3], [1, 2, 3], True),
        ([1, 2], [1, None, 2], False),
        ([1, 2, 1], [1, 1, 2], False),
    ],
)
def test_is_same_tree(p, q, expected):
    assert is_same_tree(build_tree(TreeNode, p), build_tree(TreeNode, q)) is expected
