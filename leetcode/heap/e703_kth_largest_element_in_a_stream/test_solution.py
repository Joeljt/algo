from leetcode.heap.e703_kth_largest_element_in_a_stream.solution import KthLargest


def test_kth_largest_example1():
    obj = KthLargest(3, [4, 5, 8, 2])
    assert obj.add(3) == 4
    assert obj.add(5) == 5
    assert obj.add(10) == 5
    assert obj.add(9) == 8
    assert obj.add(4) == 8


def test_kth_largest_example2():
    obj = KthLargest(4, [7, 7, 7, 7, 8, 3])
    assert obj.add(2) == 7
    assert obj.add(10) == 7
    assert obj.add(9) == 7
    assert obj.add(9) == 8
