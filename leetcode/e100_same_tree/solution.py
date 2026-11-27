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
    return get_tree_str(p) == get_tree_str(q)

def get_tree_str(root: Optional[TreeNode]) -> str:
    if root is None:
        return "#"
    return f"{root.val},{get_tree_str(root.left)},{get_tree_str(root.right)}"

def get_tree_str1(root: Optional[TreeNode]) -> str:
    result = []
    stack = [root]

    while stack:
        root = stack.pop()

        if root is None:
            result.append("None")
        else:
            result.append(str(root.val))
            stack.append(root.left)
            stack.append(root.right)    

    return "".join(result)