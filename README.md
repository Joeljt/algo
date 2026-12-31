# 算法练习

用 Python 手写 LeetCode。数据结构用语言自带的。

题型顺序、每周节奏、过关标准、卡住怎么办，都在 [PLAN.md](PLAN.md)。

## 一道题怎么写

1. 在 `solution.py` 顶部先写**决定性条件**，再写不变量和变量含义（格式见 [PLAN.md](PLAN.md)）。
2. 自己把步骤写成 Python。可以查语法，不要让 AI 把函数写出来。
3. 运行 `.venv/bin/pytest leetcode/<题型>/<题目目录>`。
4. 讲解题隔天从空文件在 LeetCode 默写到 AC，才算完成。

## 当前位置

| 状态 | 内容 |
| --- | --- |
| 已完成 | 同向双指针 283、27；滑动窗口 209、3、643；哈希 1、49、128（217 作热身）；对撞指针 167、11、15；区间 56、57、435；栈 20、155、739；二分 704、35、34；链表 206、21、141；树的深度优先 104、100、543；广度优先 102、199、200。本地测试通过；LeetCode AC 与默写按 [PLAN.md](PLAN.md) 自查 |
| 即将开始（堆，12/28–1/3） | [703](leetcode/heap/e703_kth_largest_element_in_a_stream/solution.py)、[1046](leetcode/heap/e1046_last_stone_weight/solution.py)、[347](leetcode/arrays_and_hashing/m347_top_k_frequent_elements/solution.py) |
| 已建模板 | 堆（12/28–1/3）：703、1046、347。回溯（1/4–1/10）：[78](leetcode/backtracking/m78_subsets/solution.py)、[46](leetcode/backtracking/m46_permutations/solution.py)、[39](leetcode/backtracking/m39_combination_sum/solution.py) |
| 复习 | 规则见 [PLAN.md 复习](PLAN.md#复习)。当前 A 级：283、209、1、167、56、20、704、206、104、102；B 级：27、3、643、49、128、11、15、57、435、155、739、35、34、21、141、100、543、199、200 |

模板建到回溯周（1/4–1/10）。贪心及之后到了那一周再建。

题目按 [NeetCode 150](https://neetcode.io/practice/practice/neetcode150) 的题型放在 `leetcode/<题型>/` 下，例如 `leetcode/trees/e104_maximum_depth_of_binary_tree/`。

## 命令

```bash
python3 -m venv .venv
.venv/bin/pip install "pytest>=7,<9"
.venv/bin/pytest leetcode/sliding_window/m3_longest_substring_without_repeating
```
