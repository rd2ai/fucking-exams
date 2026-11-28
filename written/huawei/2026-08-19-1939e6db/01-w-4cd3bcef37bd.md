# 迷宫逃脱

## 题目

#### 题目描述

给定一个 `m × n` 网格，各单元格含义如下：

- `0`：空地，可以通行；
- `1`：墙，不能通行；
- `2`：陷阱，进入后损失 1 点生命值；
- `3`：起点，全图唯一；
- `4`：出口，全图唯一；
- `5`：生命药水，进入后生命值恢复到初始上限。

探险者初始生命值为 `k`，每次可向上、下、左、右移动一格。生命值降到 `0` 时立即倒下。求从起点到出口的最少步数；无法到达时输出 `-1`。

#### 输入描述

第一行输入三个整数 `m n k`。接下来 `m` 行，每行输入 `n` 个整数表示网格。

#### 样例

输入

```text
3 4 2
3 2 0 2
2 0 1 4
5 0 0 2
```

输出

```text
6
```

## 题解

### 思路
从同一格出发，剩余生命值不同，后续能走的路线也不同，所以只用坐标判重会漏掉可行路径。把状态写成 (行,列,生命值)，每次移动按陷阱、药水或普通格更新生命值。

所有移动都花一步，用 BFS 逐层扩展。更新后生命值仍为正的状态才能入队，第一次走到出口就是最短路。用完整状态去重，允许带着不同生命值重新到达同一位置。

### 代码
```python
import sys
from collections import deque

def solveTechGuide():
    input = sys.stdin.buffer.readline
    m, n, full_hp = map(int, input().split())
    grid = [list(map(int, input().split())) for _ in range(m)]

    start = None
    for i in range(m):
        for j in range(n):
            if grid[i][j] == 3:
                start = (i, j)
                break
        if start is not None:
            break

    sx, sy = start
    queue = deque([(sx, sy, full_hp, 0)])
    seen = {(sx, sy, full_hp)}
    directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

    while queue:
        x, y, hp, steps = queue.popleft()
        if grid[x][y] == 4:
            print(steps)
            return

        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if not (0 <= nx < m and 0 <= ny < n):
                continue
            cell = grid[nx][ny]
            if cell == 1:
                continue

            next_hp = hp
            if cell == 2:
                next_hp -= 1
            elif cell == 5:
                next_hp = full_hp

            if next_hp <= 0:
                continue
            state = (nx, ny, next_hp)
            if state not in seen:
                seen.add(state)
                queue.append((nx, ny, next_hp, steps + 1))

    print(-1)

if __name__ == "__main__":
    solveTechGuide()
```

### 复杂度
最多有 `m × n × k` 个状态。

- 时间复杂度：$O(mnk)$；
- 空间复杂度：$O(mnk)$。
