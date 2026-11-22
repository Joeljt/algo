"""104. 二叉树的最大深度

https://leetcode.cn/problems/maximum-depth-of-binary-tree/

二叉树 root，返回最大深度（根到最远叶子的结点数）。空树深度为 0。

决定性条件：

不变量：

步骤：
"""

from __future__ import annotations

from typing import Optional


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: Optional[TreeNode] = None,
        right: Optional[TreeNode] = None,
    ):
        self.val = val
        self.left = left
        self.right = right


def max_depth(root: Optional[TreeNode]) -> int:
    raise NotImplementedError
