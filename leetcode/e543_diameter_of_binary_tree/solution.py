"""543. 二叉树的直径

https://leetcode.cn/problems/diameter-of-binary-tree/

二叉树 root，返回直径：任意两结点间最长路径的边数。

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


def diameter_of_binary_tree(root: Optional[TreeNode]) -> int:
    raise NotImplementedError
