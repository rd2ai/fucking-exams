# 冷链物流网络最小总代价

## 题目

#### 题目描述

有 `N` 个城市和 `M` 条已有双向公路。可以花费 `W` 开通某条公路作为冷链干线，也可以在城市 `i` 花费 `C_i` 建物流集散中心。所有建有中心的城市通过航空通道直接互通。求使所有城市连通的最小总代价。

必须至少建一个中心，即使 `N=1` 也如此。

输入格式：首行 `N,M`，`1≤ N≤10^5`，`0≤ M≤2×10^5`；第二行给出 `N` 个中心费用，`1≤ C_i≤10^9`；接下来 `M` 行各给 `u,v,W`，`1≤ u,v≤ N`，`u≠ v`，`1≤ W≤10^9`，没有重边。

输出格式：一个整数，表示最小总代价。输入结构和样例均为单组数据，没有额外的测试组数。

#### 样例

输入

```
4 3
50 50 50 10
1 2 10
2 3 10
3 4 100
```

输出

```
80
```

## 题解

### 思路

#### 把“建中心”变成接向天空的边

新增虚拟节点0，城市i与0连费用C[i]的边。选这条边就表示在城市i建中心；所有建中心城市经0互通，公路仍按原费用连接。

于是要求变成：用最小费用连接包括0在内的N+1个节点。Kruskal按边权排序，只有连接不同连通块时才选边，选够N条得到最小生成树。

#### 为什么恰好表达原问题

任一原方案，把各中心连到0，就得到扩展图的连通方案；扩展图中连接0的边，对应建设的中心，其余边对应道路。0必须被连通，所以自然至少建设一个中心。N=1时，也必须选唯一中心费用。

### 代码

```python
import sys
input = sys.stdin.readline

def min_total_cost(n, cost, roads):
    edges = [(weight, 0, i + 1) for i, weight in enumerate(cost)]
    edges.extend((weight, u, v) for u, v, weight in roads)
    edges.sort()
    parent = list(range(n + 1))
    size = [1] * (n + 1)

    def find(x):
        while x != parent[x]:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = picked = 0
    for weight, u, v in edges:
        u, v = find(u), find(v)
        if u == v:
            continue
        if size[u] < size[v]:
            u, v = v, u
        parent[v] = u
        size[u] += size[v]
        total += weight
        picked += 1
        if picked == n:
            break
    return total

def solveTechGuide():
    n, m = map(int, input().split())
    cost = list(map(int, input().split()))
    roads = [tuple(map(int, input().split())) for _ in range(m)]
    print(min_total_cost(n, cost, roads))

solveTechGuide()
```

### 复杂度

时间复杂度：`O((N+M)log(N+M))`，排序占主导。

空间复杂度：`O(N+M)`。
