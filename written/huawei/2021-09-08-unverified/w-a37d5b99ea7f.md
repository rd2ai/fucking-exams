# 树分割的最优节点

## 题目

### 题目描述
一棵二叉树的节点编号0～n-1，各有一个可为负的权值。选择一个非根节点，断开它与父亲的边，将树分成两部分，使两部分权值和之差的绝对值最大。相同时输出编号最小者。

### 输入描述
第一行n，第二行n个权值，接下来n-1行父节点、子节点。树根由没有父亲的节点确定，左右次序不影响本题。

### 输出描述
输出所选节点编号；n=1时没有合法分割，输出-1。

### 示例
输入：
```text
4
4 9 -7 -8
0 1
0 3
1 2
```
输出：
```text
3
```

## 题解

### 思路
设全树权值和为total，某非根节点的子树和为sub。断开后两部分分别为sub、total-sub，差值就是|total-2×sub|。

因此只需一次后序求出所有子树和，再枚举非根节点。差值更大时更新；差值相同时比较节点编号。

负权值不影响这个等式，不能用子树节点数量代替权值。采用迭代逆序汇总、long保存求和，时间、空间复杂度均为 O(n)。

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
    static void solveTechGuide(){
        FastScanner sc=new FastScanner();int n=sc.nextInt();long[] sum=new long[n];for(int i=0;i<n;i++)sum[i]=sc.nextLong();
        List<Integer>[] child=new ArrayList[n];int[] parent=new int[n];Arrays.fill(parent,-1);for(int i=0;i<n;i++)child[i]=new ArrayList<>();
        for(int i=1;i<n;i++){int u=sc.nextInt(),v=sc.nextInt();parent[v]=u;child[u].add(v);}
        if(n==1){System.out.println(-1);return;}int root=0;while(parent[root]!=-1)root++;
        int[] order=new int[n];order[0]=root;int size=1;for(int i=0;i<size;i++)for(int v:child[order[i]])order[size++]=v;
        for(int i=n-1;i>0;i--){int v=order[i];sum[parent[v]]+=sum[v];}
        long best=-1;int answer=-1;for(int v=0;v<n;v++)if(v!=root){long difference=Math.abs(sum[root]-2*sum[v]);if(difference>best||(difference==best&&v<answer)){best=difference;answer=v;}}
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
