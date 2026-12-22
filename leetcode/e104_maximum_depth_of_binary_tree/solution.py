"""104. 二叉树的最大深度

https://leetcode.cn/problems/maximum-depth-of-binary-tree/

二叉树 root，返回最大深度（根到最远叶子的结点数）。空树深度为 0。

决定性条件：
- 空树没有结点，深度是 0。最小的非空树只有当前这一个结点，深度是 1。
- 非空树的深度 = 自己占的 1 + 左右里更深的那一侧，所以用 max，不是把左右加起来。
- 返回值是「以当前结点为根的子树有多深」，不是这个结点在整棵树的第几层。

不变量：
- 对任意结点调用，返回的都是以它为根的子树深度；空结点 0，叶子是 1 + max(0, 0) = 1。
- 先问完左右子树（同一问题、更小的树），再拼当前这一层。

步骤：
1. root 是 None，返回 0。
2. 分别求左、右子树深度。
3. 返回 max(左, 右) + 1。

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
    if root is None:
        return 0

    left = max_depth(root.left)
    right = max_depth(root.right)

    return max(left, right) + 1