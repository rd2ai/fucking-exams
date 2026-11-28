# 经过指定边的最长路径

## 题目

### 题目描述
有一棵 n 个节点的树，有一条边被选定。小美想知道对于所有经过这条选定边的所有树上简单路径，最长的那条有多长。一条简单的路径的长度指这条简单路径上的边的个数。
### 输入描述
第一行一个整数 n，表示树的节点个数。

第二行 n-1 个整数，第 i 个整数 pi 表示节点 i+1 和 pi 之间有一条边相连。

第三行两个整数 x, y，表示这条选定的边。保证这条边一定是树上的一条边。

对于全部数据，2 ≤ n ≤ 1e5, 1 ≤ pi ≤ n, 1 ≤ x, y ≤ n, x ≠ y。保证输入数据正确描述一棵树，并且 (x, y) 是树上的一条边。

### 输出描述
输出一行，一个整数，表示所有经过选定边的树上简单路径中，最长的那条的长度。

### 样例
#### 输入

```text
7
1 2 3 4 5 3
3 7
```

#### 输出

```text
4
```

## 题解

### 思路
删去指定边(x,y)，树会分成两部分。任何经过这条边的简单路径，都由“x这一侧到x的一段”“边(x,y)”“y到另一端的一段”组成。

两侧互不相交，可以独立选取最长的一段。分别从x和y出发，禁止走向对面的端点，求各自分量内到起点的最远距离dx、dy，答案就是dx+1+dy。这里求的是到固定端点的最远距离，不是两个分量各自的直径。

用显式栈或队列记录父节点和距离，避免长链递归溢出。每个节点只在所属一侧遍历一次，时间、空间均O(n)。

#### Python

```python
import sys
def farthestTechGuide(g,start,blocked):
    best=0;stack=[(start,blocked,0)]
    while stack:
        u,parent,d=stack.pop();best=max(best,d)
        for v in g[u]:
            if v!=parent:stack.append((v,u,d+1))
    return best
def solveTechGuide():
    it=iter(map(int,sys.stdin.buffer.read().split()));n=next(it);g=[[] for _ in range(n)]
    for u in range(1,n):
        v=next(it)-1;g[u].append(v);g[v].append(u)
    x=next(it)-1;y=next(it)-1
    print(farthestTechGuide(g,x,y)+1+farthestTechGuide(g,y,x))
if __name__=='__main__':solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static int farthestTechGuide(List<Integer>[]g,int start,int blocked){ArrayDeque<int[]>q=new ArrayDeque<>();q.add(new int[]{start,blocked,0});int best=0;while(!q.isEmpty()){int[]p=q.remove();best=Math.max(best,p[2]);for(int v:g[p[0]])if(v!=p[1])q.add(new int[]{v,p[0],p[2]+1});}return best;}
static void solveTechGuide(){FastScanner in=new FastScanner();int n=in.nextInt();List<Integer>[]g=new ArrayList[n];for(int i=0;i<n;i++)g[i]=new ArrayList<>();for(int u=1;u<n;u++){int v=in.nextInt()-1;g[u].add(v);g[v].add(u);}int x=in.nextInt()-1,y=in.nextInt()-1;System.out.println(farthestTechGuide(g,x,y)+1+farthestTechGuide(g,y,x));}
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
