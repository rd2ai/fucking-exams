# 至多一次中转的最低运费

## 题目

#### 题目描述

将一件包裹从城市 `S` 运到城市 `T`。共有 `N` 家物流公司，每家公司提供一条有方向的航线，航线中的城市按经过顺序给出，同一航线内城市不会重复。

使用一条航线时，可以从其中任意城市上货，在严格排在它后面的城市下货；不论运输距离多远，都支付该航线的固定费用 `C`。同一家公司的航线最多使用一次。包裹全程最多使用两条航线，即可以直达，也可以在某个城市换乘一次。求最低总费用，无可行方案则输出 `-1`。

#### 输入描述

第一行输入 `S,T,N`。随后每条航线用两行表示：第一行输入固定费用 `C` 和城市数 `M`，第二行输入按航行顺序排列的 `M` 个城市编号。

数据范围：

- `1≤ S,T≤ 10000`，`1≤ N≤ 1000`。
- `1≤ C,M≤ 10000`，所有城市编号介于 `1` 和 `10000`。
- 航线内城市互不相同；城市编号的数值大小不代表航行方向。

#### 输出描述

输出最低运费，无法到达时输出 `-1`。

#### 样例

输入

```
5 3 3
4 5
5 9 8 3 2
2 3
5 7 2
1 3
2 9 3
```

输出

```
3
```

第一条航线直达需要 4。先用第二条航线从 5 到 2，再用第三条从 2 到 3，费用为 `2+1=3`。

## 题解

### 思路

#### 只保留每个中转城市的两端最低费用

第一程需要S在航线中排在下货城市之前；第二程需要上货城市排在T之前。每条航线扫描城市顺序，分别更新`S→城市`和`城市→T`的最低固定费用，同时检查直达S→T。

枚举两张表共有的城市，把两程费用相加，与直达取最小。路线经过多少站都只付一次费用，所以无需把相邻城市当作逐段计费边。

#### 两端最低价来自同一公司也有直达覆盖

若同一条航线同时满足S→中转点和中转点→T，S、中转点、T在其中依次出现，直接从S坐到T只付一次，更便宜或相等。因此两程相加即便选中同一来源，也不会把最终最小值压到合法最优之下。

### 代码

```python
import sys

input = sys.stdin.readline

def cheapest(s, t, routes):
    inf = float('inf')
    from_s = {}
    to_t = {}
    best = inf
    for cost, cities in routes:
        pos_s = pos_t = -1
        for i, city in enumerate(cities):
            if city == s:
                pos_s = i
            if city == t:
                pos_t = i
        if 0 <= pos_s < pos_t:
            best = min(best, cost)
        if pos_s >= 0:
            for i in range(pos_s + 1, len(cities)):
                city = cities[i]
                from_s[city] = min(from_s.get(city, inf), cost)
        if pos_t >= 0:
            for i in range(pos_t):
                city = cities[i]
                to_t[city] = min(to_t.get(city, inf), cost)
    for city, cost in from_s.items():
        best = min(best, cost + to_t.get(city, inf))
    return -1 if best == inf else best

def solveTechGuide():
    s, t, n = map(int, input().split())

    def read_routes():
        for _ in range(n):
            cost, m = map(int, input().split())
            cities = list(map(int, input().split()))
            yield cost, cities

    print(cheapest(s, t, read_routes()))

if __name__ == '__main__':
    solveTechGuide()
```

### 复杂度

时间复杂度：期望 `O(H+V)`，其中 `H=Σ M_i`，`V` 为出现过的城市数。每条航线只扫描常数次，字典操作按均摊常数时间计。

空间复杂度：`O(V+M_max)`，保存两个费用字典和当前航线；生成器不会缓存所有航线。
