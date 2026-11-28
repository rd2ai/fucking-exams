# 配制溶液

## 题目

### 题目描述
实验室需要配制一种溶液。现在，小红面前有n种该物质的溶液，每一种有无限多瓶，第i种的溶液体积为xi，里面含有yi单位的该物质。小红每次可以选择一瓶溶液，将其倒入另外一瓶（假设瓶子的容量无限），即可以看作将两个瓶子内的溶液合并。此时合并的溶液体积和物质含量都等于之前两个瓶子内的之和。

特别地，如果瓶子A与B的溶液体积相同，那么A与B合并之后该物质的含量会产生化学反应，使得该物质含量增加X单位。

小红的任务是配制溶液体积恰好等于C的，且尽量浓的溶液（即物质含量尽量多）。小红想要知道物质含量最多是多少。

### 输入描述
第一行三个正整数n,X,C；

第二行n个正整数x1,x2,...,xn，中间用空格隔开；

第三行n个正整数y1,y2,...,yn，中间用空格隔开。

对于所有数据，1≤n,X,C,yi≤1000,1≤xi≤C

数据保证至少存在一种方案能够配制溶液体积恰好等于C的溶液。
### 输出描述
输出一行一个整数，表示答案。
### 样例
#### 输入

```text
3 4 16
5 3 4
2 4 1
```

#### 输出

```text
29
```

## 题解

### 思路
把最终的合并看成最后一步：体积t的溶液要么是一瓶原液，要么由两瓶较小体积a、t-a合成。定义dp[t]为恰好配出体积t时的最大物质含量，不可达记-1；先用原液更新对应体积。

枚举最后合并的两种体积：若都可达，候选为dp[a]+dp[t-a]，当a=t-a时再加反应奖励X。按t从小到大计算，两部分的体积都严格小于t，所以状态已算好，不需要反复入队。

同一种原液有无限瓶，因而两个相同体积的最优方案也可以各制作一份后合并。相同体积只需保留最大含量，合并奖励只与体积是否相等有关。

时间O(n+C²)，空间O(C)，含量用整数累计；原液自身体积等于C时也能直接作为答案。

#### Python

```python
import sys
def solveTechGuide():
    it=iter(map(int,sys.stdin.buffer.read().split()));n=next(it);bonus=next(it);target=next(it);vol=[next(it) for _ in range(n)];amount=[next(it) for _ in range(n)];dp=[-1]*(target+1)
    for x,y in zip(vol,amount):dp[x]=max(dp[x],y)
    for total in range(1,target+1):
        for left in range(1,total//2+1):
            right=total-left
            if dp[left]>=0 and dp[right]>=0:dp[total]=max(dp[total],dp[left]+dp[right]+(bonus if left==right else 0))
    print(dp[target])
if __name__=='__main__':solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){FastScanner in=new FastScanner();int n=in.nextInt(),bonus=in.nextInt(),target=in.nextInt();int[]vol=new int[n];for(int i=0;i<n;i++)vol[i]=in.nextInt();long[]dp=new long[target+1];Arrays.fill(dp,-1);for(int i=0;i<n;i++){long y=in.nextLong();dp[vol[i]]=Math.max(dp[vol[i]],y);}for(int t=1;t<=target;t++)for(int left=1;left<=t/2;left++){int right=t-left;if(dp[left]>=0&&dp[right]>=0)dp[t]=Math.max(dp[t],dp[left]+dp[right]+(left==right?bonus:0));}System.out.println(dp[target]);}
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
