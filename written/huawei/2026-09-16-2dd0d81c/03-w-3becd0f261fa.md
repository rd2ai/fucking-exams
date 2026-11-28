# 聚餐时间规划

## 题目

#### 题目描述

城市道路有单向和双向两种。你从路口 $s$ 开车前往路口 $t$ 的餐厅，并可绕路接上 $k$ 位朋友中的任意一部分。未被接的朋友自行步行去餐厅。

开车每公里需要 2 分钟，步行每公里需要 10 分钟。每位朋友要么全程步行，要么在自己的起点被接上车；道路和路口允许重复经过，车辆没有承载上限。求所有人都到达餐厅的最短时间，即最后一人到达的时刻。

#### 输入描述

第一行是 $n,m,s,t$，满足 $1\le n,m\le1000$，路口编号为 1 到 $n$。

接下来 $m$ 行每行是 $u,v,w,d$。道路长度 $1\le w\le100$；$d=0$ 表示只能从 $u$ 到 $v$，$d=1$ 表示双向。

随后一行是朋友数 $k$，$0\le k\le15$。

当 $k>0$ 时，下一行给出 $k$ 位朋友所在的路口。题目保证所有人都能到达餐厅。

#### 输出描述

输出所有人到达餐厅的最短时间，单位为分钟。

#### 样例 1

输入

```
6 7 1 6
1 2 2 1
1 3 3 1
2 4 1 0
3 4 1 0
3 5 2 0
4 6 3 1
5 6 2 1
3
2 3 5
```

输出

```
22
```

#### 样例 2

输入

```
6 7 1 6
1 2 2 1
1 3 3 1
2 4 2 0
3 4 1 0
3 5 2 0
4 6 3 1
5 6 2 1
3
2 4 5
```

输出

```
20
```

## 题解

### 思路

#### 道路图先压缩成少量关键地点

关键点是起点、各朋友位置和餐厅。Dijkstra计算关键点间最短车程；单向道路要按方向保留，反图从餐厅出发可统一求各点到餐厅的距离。

#### 枚举车接哪些人、以什么顺序接

`dp[mask][i]`表示已接mask里的朋友，车停在i时最短开车时间。再接一人就加对应最短路。到餐厅后，未被接的朋友仍按步行速度独立到达。

该方案总完成时间取“车到餐厅时间”与“所有未接朋友步行到达时间”的最大值，再对所有集合和顺序取最小。

朋友可以全不接，也可以全接；不可达的距离保持无穷。接人只在其起点发生，经过其他路口不自动缩短未接者的步行时长。

### 代码

```python
import sys
import heapq

INF = 10 ** 30

def dijkstra(graph, start):
    distance = [INF] * len(graph)
    distance[start] = 0
    heap = [(0, start)]
    while heap:
        current, node = heapq.heappop(heap)
        if current != distance[node]:
            continue
        for neighbor, weight in graph[node]:
            candidate = current + weight
            if candidate < distance[neighbor]:
                distance[neighbor] = candidate
                heapq.heappush(heap, (candidate, neighbor))
    return distance

def solveTechGuide():
    data = list(map(int, sys.stdin.buffer.read().split()))
    iterator = iter(data)
    n = next(iterator)
    m = next(iterator)
    start = next(iterator)
    target = next(iterator)

    graph = [[] for _ in range(n + 1)]
    reverse_graph = [[] for _ in range(n + 1)]
    for _ in range(m):
        u = next(iterator)
        v = next(iterator)
        weight = next(iterator)
        direction = next(iterator)
        graph[u].append((v, weight))
        reverse_graph[v].append((u, weight))
        if direction == 1:
            graph[v].append((u, weight))
            reverse_graph[u].append((v, weight))

    friend_count = next(iterator)
    friends = [next(iterator) for _ in range(friend_count)]

    from_start = dijkstra(graph, start)
    to_target = dijkstra(reverse_graph, target)

    if friend_count == 0:
        print(2 * from_start[target])
        return

    between = [[0] * friend_count for _ in range(friend_count)]
    for i, position in enumerate(friends):
        distance = dijkstra(graph, position)
        for j, other in enumerate(friends):
            between[i][j] = distance[other]

    state_count = 1 << friend_count
    dp = [[INF] * friend_count for _ in range(state_count)]
    for i, position in enumerate(friends):
        dp[1 << i][i] = from_start[position]

    for mask in range(1, state_count):
        remaining = (state_count - 1) ^ mask
        for last in range(friend_count):
            current = dp[mask][last]
            if current == INF:
                continue
            bits = remaining
            while bits:
                bit = bits & -bits
                nxt = bit.bit_length() - 1
                new_mask = mask | bit
                candidate = current + between[last][nxt]
                if candidate < dp[new_mask][nxt]:
                    dp[new_mask][nxt] = candidate
                bits -= bit

    walk_time = [10 * to_target[position] for position in friends]
    subset_max = [0] * state_count
    for mask in range(1, state_count):
        bit = mask & -mask
        index = bit.bit_length() - 1
        subset_max[mask] = max(subset_max[mask ^ bit], walk_time[index])

    all_friends = state_count - 1
    answer = max(2 * from_start[target], subset_max[all_friends])
    for mask in range(1, state_count):
        drive = min(
            dp[mask][last] + to_target[friends[last]]
            for last in range(friend_count)
        )
        if drive == INF:
            continue
        walk = subset_max[all_friends ^ mask]
        answer = min(answer, max(2 * drive, walk))

    print(answer)

solveTechGuide()
```

### 复杂度

时间复杂度：$O((k+2)(n+m)\log n+2^k k^2)$。共执行 $k+2$ 次 Dijkstra，状压转移枚举状态、终点和下一位朋友。

空间复杂度：$O(n+m+k^2+2^k k)$，包括正反图、关键点距离和 DP 表。
