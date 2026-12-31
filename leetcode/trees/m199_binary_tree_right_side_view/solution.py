"""199. 二叉树的右视图

https://leetcode.cn/problems/binary-tree-right-side-view/

二叉树 root，返回从右侧能看到的结点值（每层最右边一个）。空树返回空列表。

决定性条件：
- 右视图是每层最右边的那个结点，不一定是右孩子。某一层右边没有结点时，左边那个仍然能从右侧看到。
- 答案按层从上到下，每层只取一个值。不能只沿着右孩子走，也不能把整层都输出。
- 层序从左到右处理时，当前层最后一个出队的结点就是这一层最右边的。骨架和 102 相同，只是每层只记最后一个。

不变量：
- 外层 while queue 刚进来时，queue 里恰好是当前层从左到右的全部结点。
- currLevel 是进入本层时的队列长度；内层处理这 currLevel 个结点，孩子入队后属于下一层。
- 只有 i == currLevel - 1 时才把 curr.val 写入 res；res 里已有上面各层从右侧看到的值。

步骤：
1. root 是 None，返回 []。
2. 根入队。队列非空时：记下当前长度，从左到右弹出这么多个结点；若是本层最后一个，把它的值加入 res。
3. 非空的左右孩子依次入队。队列空了返回 res。

变量：queue 待处理结点；currLevel 本层结点数；i 本层已处理个数；curr 当前弹出的结点；res 每层最右边的值。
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


def right_side_view(root: Optional[TreeNode]) -> list[int]:
    if root is None:
        return []

    queue = deque([root])
    res = []

    while queue:

        # 用当前队列里元素的数量作为当前层的信息，逐个取出
        currLevel = len(queue)
        for i in range(currLevel):

            # 逐个取出当前层的每个值，但是只记录最右侧那个，也就是从右边看过去能看到的那个
            curr = queue.popleft()
            if i == currLevel - 1:
                res.append(curr.val)

            # 如果有子树就添加到队列里，下一层再打印
            if curr.left is not None:
                queue.append(curr.left)
            if curr.right is not None:
                queue.append(curr.right)
    
    return res
