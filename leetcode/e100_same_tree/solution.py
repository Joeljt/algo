"""100. 相同的树

https://leetcode.cn/problems/same-tree/

两棵二叉树 p、q，判断结构和结点值是否完全相同。

决定性条件：
- 两棵树相同 = 当前这一对结点对得上，并且左对左相同、右对右相同。
- 比的是 p 的左 vs q 的左、p 的右 vs q 的右；不是同一棵树左右互比，也不是交叉比。
- 一对都空：最小的「相同」，返回 True。一个空一个不空：结构已经不同，返回 False。两个都有再比 val。

不变量：
- 每次调用比较的都是对应位置的一对结点；当前层只比这一对的值，子树交给同一个函数。
- 拿掉左右递归，剩下的就是在比最小的一棵树（两个结点这一层）相不相同。

步骤：
1. 都是 None，返回 True；恰好一个是 None，返回 False。
2. 比 p.val 和 q.val。
3. 递归比 (p.left, q.left) 和 (p.right, q.right)。
4. 三个都真才是同一棵树。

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
    if p == None and q == None:
        return True
    elif (p is None and q is not None) or (q is None and p is not None):
        return False

    root = p.val == q.val
    left = is_same_tree(p.left, q.left)
    right = is_same_tree(p.right, q.right)

    return root and left and right

def is_same_tree1(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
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