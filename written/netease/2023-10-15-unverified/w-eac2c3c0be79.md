# 语言交流

## 题目

### 题目描述
小易和朋友一共n个人，一共有 m 种语言，每个人可能会多种语言，两个人可以交流当且仅当他们至少有一种共同的语言。小易想知道，她和朋友们最少需要多少次学习，任何人都可以和其他人进行交流。如果 A和B可以交流，B和C可以交流，那么A和C也可以间接的交流。

### 输入描述
第一行包含两个正整数n和m，表示小易的朋友的数量和语言的数量
接下来n行，每行第一个数ki，表示第i个人会ki种语言，接下来ki个数ai1，ai2...,aik，表示第i个人会的语言的编号。
1<=n<=1000
1<=m<=1000
1<=aij<=m
0<=ki<=m

### 输出描述
输出一个整数，表示小易和朋友们最少需要学习的人次。
### 样例
#### 输入

```
3 3
1 1
1 2
1 3
```

#### 输出

```
2
```
#### 样例说明
第二个人学习第一种语言，第三个人学习第二种语言，这样第一个人可以和第二个人交流，第二个人可以和第三个人交流。所有人都可以互相直接或间接交流。

一次学习指一个人掌握一种新语言，按人次计数；目标还要求每个人最终至少会一种语言。

## 题解

### 思路
把能直接或间接交流的人视为同一连通分量。对每种语言记住第一个会它的人，后来遇到同语言的人，用并查集合并，不需要两两比较所有人。

若已经有人会语言，设当前有c个连通分量。一次“某人学习一种语言”最多连起两个旧分量，因此至少需要c-1次；让每个其他分量选一个人学习基准分量已有的语言，恰好c-1次即可。

若没有任何人会语言，需要所有n人都学同一种语言，答案为n。这里统计的是人次，同一种语言由不同人学习要分别计数。

设原语言掌握记录总数为K，按大小合并与路径压缩的总时间近似O(n+m+K)，空间O(n+m)。

#### Python

```python
import sys
def solveTechGuide():
    it=iter(map(int,sys.stdin.buffer.read().split()));n=next(it);m=next(it);parent=list(range(n));size=[1]*n;first=[-1]*(m+1);has=False
    def findTechGuide(x):
        while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
        return x
    for person in range(n):
        for _ in range(next(it)):
            lang=next(it);has=True
            if first[lang]<0:first[lang]=person
            else:
                a=findTechGuide(person);b=findTechGuide(first[lang])
                if a!=b:
                    if size[a]<size[b]:a,b=b,a
                    parent[b]=a;size[a]+=size[b]
    print(sum(parent[i]==i for i in range(n))-1 if has else n)
if __name__=='__main__':solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static int[]parent,size;
static int findTechGuide(int x){while(parent[x]!=x){parent[x]=parent[parent[x]];x=parent[x];}return x;}
static void solveTechGuide(){FastScanner in=new FastScanner();int n=in.nextInt(),m=in.nextInt();parent=new int[n];size=new int[n];for(int i=0;i<n;i++){parent[i]=i;size[i]=1;}int[]first=new int[m+1];Arrays.fill(first,-1);boolean has=false;for(int person=0;person<n;person++){int k=in.nextInt();while(k-->0){int lang=in.nextInt();has=true;if(first[lang]<0)first[lang]=person;else{int a=findTechGuide(person),b=findTechGuide(first[lang]);if(a!=b){if(size[a]<size[b]){int t=a;a=b;b=t;}parent[b]=a;size[a]+=size[b];}}}}int groups=0;for(int i=0;i<n;i++)if(parent[i]==i)groups++;System.out.println(has?groups-1:n);}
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
