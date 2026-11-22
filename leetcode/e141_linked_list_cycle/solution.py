"""141. 环形链表

https://leetcode.cn/problems/linked-list-cycle/

链表 head，判断是否存在环（某个结点的 next 指向前面已出现的结点）。

决定性条件：
- 只判断有没有环，不找入口。slow 和 fast 指到同一个结点就可以返回 True。找入口是 142：再让一个指针从头、一个从相遇点同速走。
- 不能改结点。提交时的 ListNode 只有 val 和 next，visited 写不进去。
- 进阶只要常数额外空间，用一快一慢（has_cycle）。允许额外空间跟结点数成正比时，用集合记下结点本身（has_cycle1），不要记 val，值可以重复。

不变量：
- slow、fast 都从 head 出发。每一轮 slow 走 1 步，fast 走 2 步；这一轮开始时 fast 和 fast.next 都不是 None。
- 无环：链表有尾，fast 先走到 None，循环结束。
- 有环：fast 在环上每次比 slow 多走 1 步，沿环的距离每次缩小 1，必然会指到同一个结点。

步骤：
1. slow = fast = head。
2. 当 fast 与 fast.next 都非空：slow = slow.next，fast = fast.next.next；若 slow == fast，返回 True。
3. 循环结束，返回 False。

slow == fast 比的是结点对象，不是 val。勿在 fast.next 为空时停住 fast 再比：slow 会走到它旁边，无环的 [1, 2, 3] 会返回 True。
"""

from __future__ import annotations

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional[ListNode] = None):
        self.val = val
        self.next = next

# 使用两个指针遍历链表，一个一次看一步，一个一次看两步
# 无环链表：看两步的会先一步抵达 None，只要能遍历到 None 就说明链表有尾，跳出即可
# 有环链表：以 0,1,2,3,4,1 为例
# 一次走一步的指针正常遍历，在 1,2,3,4 之间循环
# 一次走两步的指针，遍历顺序是 0,2,4,2,4,2,4.... 最后会在某个位置追上比它更慢的指针
# 另一个例子，0,1,2,3,1
# 慢指针在 1,2,3 之间循环
# 快指针遍历顺序是 0,2,1,3,2,1,3,2,1,3，同样会在某个位置套圈慢指针，以此为据判定为有环
def has_cycle(head: Optional[ListNode]) -> bool:
    slow = head
    fast = head

    while fast != None and fast.next != None:
        # 慢指针一次向后看一个
        slow = slow.next
        # 快指针一次向后跳两个
        fast = fast.next.next

        # 如果快指针反过来追上了慢指针，说明有环
        if slow == fast:
            return True

    return False

# 使用容器记录每一个遍历过的节点，遍历前检查是否存在
# 或者给节点直接加 visited 属性也行，也是 O(1) 的空间复杂度，但是一般不允许更改节点属性
def has_cycle1(head: Optional[ListNode]) -> bool:
    visited = set()
    while head != None:
        if head in visited: return True
        visited.add(head)
        head = head.next
    return False