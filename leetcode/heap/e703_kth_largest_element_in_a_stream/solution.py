"""703. 数据流中的第 K 大元素

https://leetcode.cn/problems/kth-largest-element-in-a-stream/

设计一个找到数据流中第 k 大元素的类。注意是排序后的第 k 大元素，不是第 k 个不同的元素。
实现 KthLargest：用 k 和初始数组 nums 初始化；add(val) 把 val 插入数据流后，返回当前第 k 大的元素。

决定性条件：

不变量：

步骤：
"""


class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        raise NotImplementedError

    def add(self, val: int) -> int:
        raise NotImplementedError
