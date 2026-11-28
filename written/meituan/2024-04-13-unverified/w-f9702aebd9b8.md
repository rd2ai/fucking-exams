# 同时包含红黑节点的子树

## 题目

### 题目描述
小美有一棵有 n个节点的树，根节点为1号节点，树的每个节点是红色或者黑色，她想知道有多少节点的子树中同时包含红点和黑点。

### 输入描述
第一行输入一个整数 n(1<=n<=10^5)表示节点数量。

第二行输入一个长度为 n 的字符串 s 表示节点的颜色，第i 个节点的颜色为si ，若 si 为 'B' 表示节点的颜色为黑色，若 si 为 'R' 则表示节点的颜色为红色。

接下来n-1 行，每行输入两个整数 u,v(1<=u,v<=n)表示树上的边。
### 输出描述
输出一个整数表示答案。
### 样例
#### 输入

```
3
BRB
1 2
2 3
```

#### 输出

```
2
```
#### 样例说明
1号和2号节点的子树都满足条件。

## 题解

### 思路
以1为根，子树包含节点自身及其所有后代。用二进制掩码记录颜色：红为1，黑为2，两种都有为3。节点的子树颜色，就是自身颜色与所有孩子子树颜色的按位或。

先从根遍历，记录父节点和访问顺序，再逆序处理，让孩子先于父亲汇总。最后统计掩码为3的节点。不能按节点编号直接传递，也不能把父节点一侧的颜色算进当前子树。

这里是普通树的红黑染色统计，与平衡搜索树“红黑树”的旋转规则无关。使用迭代遍历避免链状树递归过深，时间和空间均为O(n)。

#### Python

```python
import sys
def solveTechGuide():
    tokens=iter(sys.stdin.buffer.read().split());n=int(next(tokens));colors=next(tokens).decode();graph=[[] for _ in range(n)]
    for _ in range(n-1):
        u=int(next(tokens))-1;v=int(next(tokens))-1;graph[u].append(v);graph[v].append(u)
    parent=[-1]*n;order=[0];parent[0]=0
    for u in order:
        for v in graph[u]:
            if v!=parent[u]:parent[v]=u;order.append(v)
    mask=[1 if c=='R' else 2 for c in colors]
    for u in reversed(order[1:]):mask[parent[u]]|=mask[u]
    print(sum(value==3 for value in mask))
if __name__ == "__main__":
    solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){FastScanner in=new FastScanner();int n=in.nextInt();String colors=in.next();List<Integer>[]graph=new ArrayList[n];for(int i=0;i<n;i++)graph[i]=new ArrayList<>();for(int i=0;i<n-1;i++){int u=in.nextInt()-1,v=in.nextInt()-1;graph[u].add(v);graph[v].add(u);}int[]parent=new int[n],order=new int[n],mask=new int[n];Arrays.fill(parent,-1);parent[0]=0;order[0]=0;int count=1;for(int i=0;i<count;i++){int u=order[i];for(int v:graph[u])if(v!=parent[u]){parent[v]=u;order[count++]=v;}}for(int i=0;i<n;i++)mask[i]=colors.charAt(i)=='R'?1:2;for(int i=n-1;i>0;i--){int u=order[i];mask[parent[u]]|=mask[u];}int answer=0;for(int value:mask)if(value==3)answer++;System.out.println(answer);}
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
