"""100. 相同的树

https://leetcode.cn/problems/same-tree/

两棵二叉树 p、q，判断结构和结点值是否完全相同。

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


def is_same_tree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    raise NotImplementedError
