"""543. 二叉树的直径

https://leetcode.cn/problems/diameter-of-binary-tree/

二叉树 root，返回直径：任意两结点间最长路径的边数。

决定性条件：
- 过当前结点的最长路 = 左子树深度 + 右子树深度。深度是 104 那种「从当前结点往下走到最远叶子」（空 0，叶子 1），left + right 正好是这条路的边数。
- 这不是自动等于「以它为根的子树直径」：那条路可能整段都在某个孩子下面、不过当前结点。所以每个结点都要算一次，答案是全场 max，不能只在整棵树的根上加一次。
- 递归问子树要的还是深度（104）；题目要的直径记在外层。函数 return 深度，不要 return left + right。只记一个数字，还原不出路径。

不变量：
- depth 对任意结点返回的都是以它为根的子树深度，和 104 一样；空 0，叶子 1。
- ans 是目前见过的所有结点上 left + right 的最大值；depth 里赋值必须 nonlocal，改的是外层那一份。
- 后序：先有左右深度，再更新 ans，再把深度交给父结点。

步骤：
1. ans = 0。内部 depth 就是 104。
2. node 是 None，返回 0；否则先求左右深度。
3. ans = max(ans, left + right)。
4. 返回 max(left, right) + 1。
5. 调用完 depth(root) 后返回 ans。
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
    ans = 0

    def depth(node: Optional[TreeNode]):
        nonlocal ans
        if node is None:
            return 0
        left = depth(node.left)
        right = depth(node.right)
        ans = max(ans, left + right)  # 过当前结点的最长路，不是这棵子树的直径
        return max(left, right) + 1
    
    depth(root)
    return ans
