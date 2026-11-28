# 时标同步

## 题目

#### 题目描述

系统有 $N$ 个芯片，编号为 $0$ 到 $N-1$。芯片 $i$ 的时标优先级为 $pri_i$。剩余通信链路是双向的，时标信息可以沿链路传递，因此每个连通分量构成一个时标域。

每个时标域选择一个芯片作为时标源：优先级最大的芯片优先；如果最大优先级对应多个芯片，则选编号最小的芯片。域内所有芯片同步这个时标源。

给定故障后仍然连通的链路，以及若干待查询芯片，输出每个查询芯片所属时标域的时标源编号。没有任何链路的芯片独自构成一个域。

#### 输入格式与约束

- 第一行是 $N,M$：芯片数和链路数，$1\le N\le 10^5$，$0\le M\le 2\times 10^5$。
- 第二行是 $N$ 个优先级，$0\le pri_i\le 10^5$。
- 接下来 $M$ 行，每行两个编号 $X,Y$，表示二者之间有双向链路，$0\le X,Y<N$。
- 下一行是查询数 $Q$，$1\le Q\le 10^5$。
- 最后一行是 $Q$ 个查询编号 $Z$，$0\le Z<N$。

#### 输出格式

输出一行 $Q$ 个整数，按查询顺序给出时标源编号，使用空格分隔。

#### 样例 1

输入

```
4 2
1 3 2 2
0 1
3 2
3
1 2 0
```

输出

```
1 2 1
```

解释：域 $\{0,1\}$ 中芯片 $1$ 的优先级更大；域 $\{2,3\}$ 中两个芯片优先级相同，选择编号较小的 $2$。因此查询 $1,2,0$ 分别得到 $1,2,1$。

## 题解

### 思路

#### 先把能互相传时标的芯片归为一组

链路双向，能经过若干条边到达的芯片属于同一域。并查集先合并全部链路，每组维护自己的最优时标源：先比优先级，再比编号。

例如0号优先级5、1号优先级9，合并后代表是1号；再接入优先级9的2号，仍保留编号更小的1号。

#### 结构根与业务代表分开

并查集按大小选择结构根，保证查找效率；根上另存best，表示该组业务上应选择的时标源。合并时只比较两组原来的best，更新到新根。查询find(x)后返回best即可。

孤立芯片无需特殊合并，它自己就是一个域，也是自己的时标源。

### 代码

```python
import sys
input = sys.stdin.readline

def time_sources(n, priority, edges, queries):
    parent = list(range(n))
    size = [1] * n
    best = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for x, y in edges:
        rx, ry = find(x), find(y)
        if rx == ry:
            continue
        if size[rx] < size[ry]:
            rx, ry = ry, rx
        parent[ry] = rx
        size[rx] += size[ry]
        a, b = best[rx], best[ry]
        if priority[b] > priority[a] or (priority[b] == priority[a] and b < a):
            best[rx] = b
    return [best[find(z)] for z in queries]

def solveTechGuide():
    n, m = map(int, input().split())
    priority = list(map(int, input().split()))
    edges = (tuple(map(int, input().split())) for _ in range(m))
    # 先消费链路迭代器，查询在连通关系建立之后才读入。
    answers = time_sources(n, priority, edges, range(n))
    q = int(input())
    queries = list(map(int, sys.stdin.read().split()))
    print(' '.join(str(answers[z]) for z in queries[:q]))

if __name__ == '__main__':
    solveTechGuide()
```

### 复杂度

时间复杂度：$O((N+M+Q)\alpha(N))$，其中 $\alpha$ 是反阿克曼函数。代码先求出全部芯片的代表，再直接回答查询；按大小合并和路径压缩保证并查集操作的均摊界。

空间复杂度：$O(N+Q)$。链路逐行读取，不保留全部边；并查集、全部芯片答案占 $O(N)$，查询及输出缓冲占 $O(Q)$。
