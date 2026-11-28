# 子树加一的最少操作次数

## 题目

### 题目描述
一棵树有 N 个节点，根为 1，节点编号为 1～N。最初所有节点的值均为 1。

每次可以选择一个节点，让以它为根的子树中所有节点的值加 1。求让每个节点的值恰好等于其编号的最少操作次数；若不可能，输出 -1。

### 输入描述
第一行一个正整数 N。接下来 N-1 行，每行两个节点编号，表示一条无向边。

### 输出描述
输出最少操作次数，或 -1。

### 示例
输入：
```text
3
1 3
1 2
```
输出：
```text
3
```

## 题解

### 思路
根节点的目标值已经是 1，不能对根操作。设 u 的父亲为 p，祖先操作给两者带来的增量相同，因而以 u 为根的子树必须单独操作 u-p 次。

若存在 u<p，这个次数为负，无法完成；否则答案为所有非根节点的 u-parent[u] 之和。

用迭代遍历确定父亲，避免递归栈溢出。时间、空间复杂度均为 O(N)。

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
    static void solveTechGuide() {
        FastScanner sc = new FastScanner();
        int n = sc.nextInt();
        List<Integer>[] graph = new ArrayList[n];
        for (int i = 0; i < n; i++) graph[i] = new ArrayList<>();
        for (int i = 1; i < n; i++) {
            int a = sc.nextInt()-1, b = sc.nextInt()-1;
            graph[a].add(b); graph[b].add(a);
        }
        int[] parent = new int[n], order = new int[n];
        Arrays.fill(parent, -1); parent[0] = 0;
        int size = 1;
        long answer = 0;
        for (int i = 0; i < size; i++) {
            int u = order[i];
            for (int v : graph[u]) if (v != parent[u]) {
                if (v < u) { System.out.println(-1); return; }
                parent[v] = u; order[size++] = v; answer += v-u;
            }
        }
        System.out.println(answer);
    }

    static class FastScanner {
        private final java.io.InputStream in = System.in;
        private final byte[] buffer = new byte[1 << 16];
        private int pos, size;
        private int read() {
            if (pos >= size) {
                try { size = in.read(buffer); pos = 0; }
                catch (java.io.IOException e) { throw new java.io.UncheckedIOException(e); }
                if (size < 0) return -1;
            }
            return buffer[pos++];
        }
        String next() {
            StringBuilder s = new StringBuilder();
            int c; do { c = read(); } while (c >= 0 && c <= 32);
            while (c > 32) { s.append((char)c); c = read(); }
            return s.toString();
        }
        int nextInt() { return Integer.parseInt(next()); }
        long nextLong() { return Long.parseLong(next()); }
    }

}
```

#### C++

```cpp
#include <iostream>
#include <vector>
using namespace std;
void solveTechGuide() {
    int n; cin >> n;
    vector<vector<int>> graph(n);
    for (int i = 1; i < n; i++) {
        int a, b; cin >> a >> b; --a; --b;
        graph[a].push_back(b); graph[b].push_back(a);
    }
    vector<int> parent(n, -1), order{0};
    parent[0] = 0;
    long long answer = 0;
    for (size_t i = 0; i < order.size(); i++) {
        int u = order[i];
        for (int v : graph[u]) if (v != parent[u]) {
            if (v < u) { cout << -1 << '\n'; return; }
            parent[v] = u; order.push_back(v); answer += v-u;
        }
    }
    cout << answer << '\n';
}
int main() { ios::sync_with_stdio(false); cin.tie(nullptr); solveTechGuide(); }
```
