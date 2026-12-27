"""200. 岛屿数量

https://leetcode.cn/problems/number-of-islands/

网格由 '1'（陆地）和 '0'（水）组成。上下左右相连的一片陆地算一座岛，返回岛的数量。

决定性条件：
- 一座岛是上下左右相连的一片 '1'，斜对角不算。同一行是否连续不够，跨行要看同一列的上一格、下一格。
- 外层扫描时，第一次遇到还是 '1' 的格子，岛数加 1，然后把这一整片淹掉。后面再扫到同一座岛时，格子已经是 '0'，会跳过。
- 邻居是格子的上、下、左、右，不是树上的左右孩子。从一块陆地出发走完能到达的陆地，对应 102 里从根走完整棵树，但这里不用按层收集答案。

不变量：
- 扫描到格子 (r, c) 时，已经数过的岛都已被改成 '0'；此时若 grid[r][c] == '1'，它属于一座尚未计数的新岛。
- 队列里的格子都已经改成 '0'。发现邻居仍是 '1' 时，先改成 '0' 再入队，同一格只会进队一次。
- flood_fill_with_queue 结束时，起点所在的那一片 '1' 全部变成 '0'，其它岛不受影响。

步骤：
1. island = 0。双重循环扫每个格子；遇到 '0' 跳过。
2. 遇到 '1'：island += 1，从该格开始队列泛洪。
3. 泛洪：起点入队并改成 '0'；出队后检查四个方向，合法且仍为 '1' 的邻居改成 '0' 并入队。
4. 扫完整张网格，返回 island。

变量：island 已发现的岛数；r、c 当前扫描位置；queue 当前岛上待扩展的格子；dirs 四个方向增量；nr、nc 邻居坐标。
"""

# 选定一个格子 (r, c)，把它四个邻居的坐标写出来，并标出哪些越界、哪些是 '1'
# r0, c0
# r<0 || c<0 || r>=len(grid) || c>=len(grid[r]) 越界
# (r, c) r 为行，往下变大，c 为列，往右变大
# 左 (r,c-1), 右（r,c+1），上（r-1, c），下(r+1, c)

#    c0 c1 c2 c3 c4
# r0  1  1  1  1  0
# r1  1  1  0  1  0
# r2  1  1  0  0  0
# r3  0  0  0  0  0 

# 以此图为例
# (r1, c4) 的相邻为：
# 左：(r1, c3) 为 1
# 右：5>=len(grid[r1])，越界
# 上：（r0, c4）为 0
# 下：（r2，c4）为 0

# （r1, c3）本身为 1，不跳过，继续扫描邻居
# 左 （r1, c2）值为 0
# 右（r1, c4） 值为 0
# 上 （r0, c3）值为 1
# 下（r2, c3）值为 0

# 从 (r0, c3) 继续看它的四个邻居，把还能走到的 '1' 都走完
# 即要顺着某一个点把每个点的上下左右都看一遍，直到越界或者为 0，并且要记录下来走过的这些点，避免重复计算
# 走过以后可以直接标为 0，下次再看到的时候就直接跳过了
#  (r0, c3) 本身为 1，继续扫描
# 左侧的 (r0, c2) 为 1, 继续扫描 (r0, c2)的相邻，同时把 (r0, c2) 改成 0
#  (r0, c2) 的左侧也为 1，继续扫描  (r0, c1)的相邻
# 依次类推，直到越界或为 0，算是找到了一片连续的岛屿，然后记数 1
# 注意这里是从左侧开始就遇到了连续的 1，每个节点都有其他三个方向需要检查，每个节点的每个方向都要确定越界或者为 0 才算完成
# 因为扫描过的位置都已经标记为了 0，所以下次看到的时候就会直接跳过，直到扫描到下一个岛屿的某个边缘起点
# 好像有点像泛洪算法的意思，但是我已经忘记泛洪算法怎么写了


from collections import deque


def num_islands(grid: list[list[str]]) -> int:
    island = 0

    for r in range(len(grid)):
        for c in range(len(grid[r])):

            # 如果当前看到的这个点是水，直接跳过
            if grid[r][c] == '0':
                continue

            # 否则从当前位置开始，依次检查所有相邻的点，直到所有相邻节点都是水或者触达边缘
            # 确定找到了一片岛屿，直接计数加一
            island += 1

            # 递归
            # flood_fill(grid, r, c)

            # 队列
            flood_fill_with_queue(grid, r, c)

    return island

def flood_fill_with_queue(grid, r, c):
    queue = deque([(r, c)])
    # 淹没节点
    grid[r][c] = '0'
    # 定义方向
    dirs = ((0, -1), (0, 1), (-1, 0), (1, 0))  # 左、右、上、下

    while queue:
        # 从起点开始，逐个检查并淹没相邻的岛屿
        (r, c) = queue.popleft()
        # 检查相邻节点是否合法，继续入队
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if isValidNode(grid, nr, nc) and grid[nr][nc] == '1':
                grid[nr][nc] = '0'
                queue.append((nr, nc))

def isValidNode(grid: list[list[str]], r, c):
    if r < 0 or c < 0: return False
    if r >= len(grid): return False
    if c >= len(grid[r]): return False
    return True

def flood_fill(grid, r, c):
    if not isValidNode(grid, r, c) or grid[r][c] == '0':
        return

    # 淹没当前节点
    grid[r][c] = '0'
    # 然后递归淹没相邻岛屿，避免重复检查
    # 左
    flood_fill(grid, r, c-1) 
    # 右
    flood_fill(grid, r, c+1) 
    # 上
    flood_fill(grid, r-1, c) 
    # 下
    flood_fill(grid, r+1, c) 