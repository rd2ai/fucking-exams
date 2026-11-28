# 送外卖的最短总路程

## 题目

### 题目描述
小淘在第三新北林市的学园城送外卖，学园城中有非常多的学校，学园城里有一个美食街。小淘每次会接一些同一个学校的订单，然后从美食街取餐出发，再骑车将外卖送到学校，最后回到美食街，以此往复。

学园城有n个结点，m 条道路，美食街为1号结点，剩下的结点都是学校，保证学园城中所有结点连通。给出小淘每次要送外卖的学校，请计算小淘最少需要骑行的距离。

### 输入描述
第一行输入三个整数n,m,p(1<=n,m,p<=10^5)，分别表示结点数、道路数、送外卖次数。

接下来 m行，每行输入三个整数u,v(1<=u,v<=n,u≠v) ,w(1<=w<=10^4) 表示结点u和v之间有一条长度为w的道路。

最后一行输入p个整数表示每次送外卖的学校a(2<=ai<=n) 。
### 输出描述
输出一个整数表示答案。
### 样例
#### 输入

```text
3 2 2
1 2 1
1 3 2
2 3
```

#### 输出

```text
6
```
#### 样例说明

小淘先从美食街骑到2号学校，再返回美食街，骑行距离为1+1=2
小淘先从美食街骑到3号学校，再返回美食街，骑行距离为2+2=4
因此总共的骑行距离为2+4=6

## 题解

### 思路
每次都从1号美食街出发，送到一个学校后回到1号，订单之间必须独立往返。因此到学校v的这一趟最低路程为2×dist[1][v]，不能把不同订单串成不回起点的路线。

道路无向、边权为正，运行一次从1出发的Dijkstra，得到所有学校的最短距离。再按订单序列累加这些距离并乘2；同一学校出现多次就重复累计。

堆中保存候选距离，已确定最短距离的节点跳过旧条目。时间O((n+m) log n+p)，空间O(n+m+p)，总路程用64位。

#### Python

```python
def solveTechGuide():
    import heapq

    def main():
        n, m, q = map(int, input().split())
        G = [[] for _ in range(n + 1)]

        for _ in range(m):
            u, v, w = map(int, input().split())
            G[u].append((v, w))
            G[v].append((u, w))

        arr = list(map(int, input().split()))

        pq = [(0, 1)]
        vis = [False] * (n + 1)
        disTo = [float('inf')] * (n + 1)
        disTo[1] = 0

        while pq:
            dis, u = heapq.heappop(pq)
            if vis[u]:
                continue
            vis[u] = True
            for v, w in G[u]:
                if not vis[v] and disTo[v] > dis + w:
                    disTo[v] = dis + w
                    heapq.heappush(pq, (disTo[v], v))

        ans = 0
        for v in arr:
            ans += disTo[v]

        print(ans * 2)

    if __name__ == "__main__":
        main()
if __name__ == "__main__":
    solveTechGuide()
```

#### C++

```cpp
#include <iostream>
#include <vector>
#include <queue>
#include <climits>
#include <functional>
using namespace std;

int solveTechGuide() {
    int n, m, q;
    cin >> n >> m >> q;

    vector<vector<pair<int, long long>>> G(n + 1);

    for (int i = 0; i < m; i++) {
        int u, v;
        long long w;
        cin >> u >> v >> w;
        G[u].emplace_back(v, w);
        G[v].emplace_back(u, w);
    }

    vector<int> arr(q);

    for (int i = 0; i < q; i++) {
        cin >> arr[i];
    }

    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> pq;
    vector<bool> vis(n + 1, false);
    vector<long long> disTo(n + 1, LLONG_MAX);
    disTo[1] = 0;
    pq.push({0, 1});

    while (!pq.empty()) {
        auto [dis, u] = pq.top();
        pq.pop();
        if (vis[u]) {
            continue;
        }
        vis[u] = true;
        for (auto [v, w] : G[u]) {
            if (!vis[v] && disTo[v] > dis + w) {
                disTo[v] = dis + w;
                pq.push({disTo[v], v});
            }
        }
    }

    long long ans = 0;
    for (int v : arr) {
        ans += disTo[v];
    }

    cout << ans * 2 << endl;

    return 0;
}
int main(){return solveTechGuide();}
```
