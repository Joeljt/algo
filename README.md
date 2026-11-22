# 算法练习

用 Python 手写 LeetCode。数据结构用语言自带的。

题型顺序、每周节奏、过关标准、卡住怎么办，都在 [PLAN.md](PLAN.md)。

## 一道题怎么写

1. 在 `solution.py` 顶部先写**决定性条件**，再写不变量和变量含义（格式见 [PLAN.md](PLAN.md)）。
2. 自己把步骤写成 Python。可以查语法，不要让 AI 把函数写出来。
3. 运行 `.venv/bin/pytest <题目目录>`。
4. 讲解题隔天从空文件在 LeetCode 默写到 AC，才算完成。

## 当前位置

| 状态 | 内容 |
| --- | --- |
| 已完成 | 同向双指针 283、27；滑动窗口 209、3、643；哈希 1、49、128（217 作热身）；对撞指针 167、11、15；区间 56、57、435；栈 20、155、739；二分 704、35、34 |
| 进行中（链表，11/16–11/22） | [206](leetcode/e206_reverse_linked_list/solution.py)、[21](leetcode/e21_merge_two_sorted_lists/solution.py)、[141](leetcode/e141_linked_list_cycle/solution.py)。本地测试通过；LeetCode AC 与默写按 [PLAN.md](PLAN.md) 自查 |
| 已建模板 | 树的深度优先（11/23–11/29）：[104](leetcode/e104_maximum_depth_of_binary_tree/solution.py)、[100](leetcode/e100_same_tree/solution.py)、[543](leetcode/e543_diameter_of_binary_tree/solution.py)。广度优先（11/30–12/6）：[102](leetcode/m102_binary_tree_level_order_traversal/solution.py)、[199](leetcode/m199_binary_tree_right_side_view/solution.py)、[200](leetcode/m200_number_of_islands/solution.py) |
| 复习 | 规则见 [PLAN.md 复习](PLAN.md#复习)。当前 A 级：283、209、1、167、56、20、704；B 级：27、3、643、49、128、11、15、57、435、155、739、35、34 |

模板建到广度优先周（11/30–12/6）。堆及之后到了那一周再建。

## 命令

```bash
python3 -m venv .venv
.venv/bin/pip install "pytest>=7,<9"
.venv/bin/pytest leetcode/m3_longest_substring_without_repeating
```
