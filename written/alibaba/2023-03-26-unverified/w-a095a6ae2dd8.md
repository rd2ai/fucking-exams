# 数组之和最小值

## 题目

### 题目描述

给定一个数组，你可以进行最多k次以下操作：

每次操作指的是：选择一个大于1的元素ai，使得 ai 除以它的一个素因子p。

试求操作结束后，数组的所有元素之和的最小值是多少？

### 输入描述
第一行输入两个正整数n和k，代表数组大小以及操作次数。

第二行输入n个正整数ai，代表数组的元素。

1≤ n,k ≤200000
1≤ ai ≤10^6

### 输出描述
一个整数，代表操作后的所有元素最小的和。
### 样例
#### 输入

```text
2 1
5 6
```

#### 输出

```text
7
```
#### 样例说明
只能操作一次，选择一个元素，5／5＝1即可，数组变成[1,6]。

## 题解

### 思路
操作的收益是x-x/p，要让总和最小，就要每次取当前最大的收益。对同一个x，选择最大素因子p能获得最大的当前收益。

为什么可以优先除最大素因子？两个素因子无论先除哪个，除完两次的结果都相同；把较大的因子放前面，只会增大第一次的收益，不影响第二次之后的状态。因此每个元素的因子都可按从大到小的顺序处理。

按这个顺序，一个元素后续的收益单调不增。所有元素各形成一条收益递减的链，用大根堆合并：取出最大收益，只弹出这一个节点，扣减总和，把操作后的新收益放回。这样的选择同时满足链的先后约束，也不会错过更大的收益。

用筛法预处理最大素因子，1不入堆。堆为空就提前停止，不强求用完k次。设最大值A，时间O(A log log A+n+k log n)，空间O(A+n)。总和用64位。

#### Python

```python
import sys,heapq
def solveTechGuide():
    it=iter(map(int,sys.stdin.buffer.read().split()));n=next(it);k=next(it);a=[next(it) for _ in range(n)];limit=max(a);factor=[0]*(limit+1)
    for p in range(2,limit+1):
        if factor[p]==0:
            for x in range(p,limit+1,p):factor[x]=p
    heap=[];total=sum(a)
    for x in a:
        if x>1:heap.append((-(x-x//factor[x]),x))
    heapq.heapify(heap)
    for _ in range(k):
        if not heap:break
        neg,x=heapq.heappop(heap);total+=neg;x//=factor[x]
        if x>1:heapq.heappush(heap,(-(x-x//factor[x]),x))
    print(total)
if __name__=='__main__':solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){FastScanner in=new FastScanner();int n=in.nextInt(),k=in.nextInt(),limit=1;int[] a=new int[n];long total=0;for(int i=0;i<n;i++){a[i]=in.nextInt();limit=Math.max(limit,a[i]);total+=a[i];}int[] factor=new int[limit+1];for(int p=2;p<=limit;p++)if(factor[p]==0)for(int x=p;x<=limit;x+=p)factor[x]=p;PriorityQueue<int[]>q=new PriorityQueue<>((u,v)->Integer.compare(v[0],u[0]));for(int x:a)if(x>1)q.add(new int[]{x-x/factor[x],x});while(k-->0&&!q.isEmpty()){int[] top=q.remove();total-=top[0];int x=top[1]/factor[top[1]];if(x>1)q.add(new int[]{x-x/factor[x],x});}System.out.println(total);}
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
