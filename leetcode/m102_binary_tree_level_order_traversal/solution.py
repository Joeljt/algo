"""102. 二叉树的层序遍历

https://leetcode.cn/problems/binary-tree-level-order-traversal/

二叉树 root，按层从左到右返回结点值。空树返回空列表。

决定性条件：
- 答案按层分组，同一层从左到右。不能把所有值收进一个列表，也不能按深度优先的顺序输出。
- 队列先进先出：先处理完当前层，孩子排在队尾，下一轮才轮到下一层。用栈会变成后进先出，同一层左右顺序会反。
- 每一层开始时，队列里正好是这一层的全部结点。用当时的 len(queue) 作为这一层要处理的个数，处理过程中新入队的孩子属于下一层。

不变量：
- 外层 while queue 刚进来时，queue 里恰好是当前层从左到右的全部结点。
- currLevel 是进入本层时的队列长度；内层每弹出一个结点，inner 增加一个值。inner 收满 currLevel 个值时，本层结束。
- 内层处理过程中新入队的都是下一层结点，不会混进当前 inner。res 里已有上面各层。

步骤：
1. root 是 None，返回 []。
2. 根入队。队列非空时：记下当前长度，弹出这么多个结点，值写入 inner，非空的左右孩子依次入队。
3. 把 inner 加入 res。队列空了返回 res。

变量：queue 待处理结点；currLevel 本层结点数；inner 本层的值；curr 当前弹出的结点；res 已完成各层。
"""

from __future__ import annotations

from collections import deque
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
    if root is None:
        return []

    # 队列里先放第 0 层：只有根
    queue = deque([root])
    res = []

    while queue:
        inner = []
        currLevel = len(queue)

        while currLevel != len(inner):
            curr = queue.popleft()  # 同层从左到右
            inner.append(curr.val)

            # 孩子属于下一层，排在队尾，本层循环不会碰到它们
            if curr.left is not None:
                queue.append(curr.left)
            if curr.right is not None:
                queue.append(curr.right)

        res.append(inner)
    
    return res