# 有限免检机会下的最长检查批次

## 题目

#### 题目描述

传送带上按顺序放置 `n` 件货物。第 `i` 件的检查时间为 `a_i`，所需模式为 `c_i∈{0,1}`。

选择一段非空连续货物作为一个批次。开始时可以直接使用第一件货物所需模式，不额外收费；批内相邻两件的模式不同时，需要增加 `D` 的切换时间。

每个批次最多使用一次免检机会：选其中至多 `K` 件连续货物，将它们的检查时间改为 0。免检货物仍占据原位置，模式以及由此产生的切换时间全部保留。

总耗时不得超过预算 `B`，求最多可以选择多少件连续货物。

#### 输入描述

第一行输入 `n,K,B,D`，第二行输入 `n` 个检查时间，第三行输入 `n` 个模式。

约束为：

- `1≤ n≤2×10^5`，`1≤ K≤ n`。
- `0≤ B≤10^18`，`0≤ D≤10^9`。
- `1≤ a_i≤10^9`，`c_i∈{0,1}`。

#### 输出描述

输出满足预算的最长批次长度。

#### 样例 1

输入

```
6 2 9 2
4 7 2 5 1 6
0 0 1 1 0 0
```

输出

```
4
```

选择前四件，免检前两件后检查时间为 `2+5=7`，模式切换一次增加 2，总耗时为 9。

#### 样例 2

输入

```
3 2 3 1
8 1 8
0 1 0
```

输出

```
2
```

任意相邻两件可以一起免检，耗时仅为一次模式切换。三件全选时，即便免检两件，仍至少需要检查时间 8 和切换时间 2。

## 题解

### 思路

#### 先算不免检时的成本

连续批次的成本由两部分组成：检查时长之和，加上相邻模式变化的切换费。两份前缀和分别统计，任意窗口都能常数时间求出原始成本。

免检会去掉至多连续K件的检查时间，但题定切换费保留。检查时间为正，窗口够长时可选满K件，最佳节省就是窗口内长度K子段的最大和；窗口长度不超过K时，可免掉全部检查时间。

#### 用窗口找最长可行批次

预先算每个K段的检查和，单调队列维护当前窗口内的最大K段。右端逐个加入，总成本减去最佳节省仍超预算，就右移左端，并清理已经离开窗口的K段起点。

缩短批次时，可以把原免检段与新区间相交作为候选，检查支出与切换次数都不会增大，最佳成本也不会增加。因此左端单调移动，双指针能保留每个右端的最长可行窗口。

### 代码

```python
from collections import deque
import sys

input = sys.stdin.readline

def longest_batch(times, modes, k, budget, switch_cost):
    n = len(times)
    prefix = [0] * (n + 1)
    switches = [0] * n
    for i, value in enumerate(times):
        prefix[i + 1] = prefix[i] + value
        if i:
            switches[i] = switches[i - 1] + (modes[i] != modes[i - 1])
    window_sum = [prefix[s + k] - prefix[s] for s in range(n - k + 1)]
    candidates = deque()
    left = answer = 0
    for right in range(n):
        start = right - k + 1
        if start >= left:
            while candidates and window_sum[candidates[-1]] <= window_sum[start]:
                candidates.pop()
            candidates.append(start)
        while True:
            while candidates and candidates[0] < left:
                candidates.popleft()
            total = prefix[right + 1] - prefix[left]
            if right - left + 1 <= k:
                saved = total
            else:
                saved = window_sum[candidates[0]]
            cost = total - saved + switch_cost * (switches[right] - switches[left])
            if cost <= budget:
                break
            left += 1
        answer = max(answer, right - left + 1)
    return answer

def solveTechGuide():
    n, k, budget, switch_cost = map(int, input().split())
    times = list(map(int, input().split()))
    modes = list(map(int, input().split()))
    print(longest_batch(times, modes, k, budget, switch_cost))

if __name__ == '__main__':
    solveTechGuide()
```

### 复杂度

时间复杂度：`O(n)`。两个端点各自至多右移 `n` 次，每个免检起点至多入队和出队各一次。

空间复杂度：`O(n)`，包括前缀数组、定长窗口和与单调队列。
