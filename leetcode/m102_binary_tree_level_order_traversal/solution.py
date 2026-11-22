"""102. 二叉树的层序遍历

https://leetcode.cn/problems/binary-tree-level-order-traversal/

二叉树 root，按层从左到右返回结点值。空树返回空列表。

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


def level_order(root: Optional[TreeNode]) -> list[list[int]]:
    raise NotImplementedError
