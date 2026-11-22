"""199. 二叉树的右视图

https://leetcode.cn/problems/binary-tree-right-side-view/

二叉树 root，返回从右侧能看到的结点值（每层最右边一个）。空树返回空列表。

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


def right_side_view(root: Optional[TreeNode]) -> list[int]:
    raise NotImplementedError
