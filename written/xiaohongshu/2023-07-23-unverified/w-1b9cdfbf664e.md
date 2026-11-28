# 精华帖子

## 题目

### 题目描述
小红书的推荐帖子列表有n个位置，编号为0到n-1，其中所有的帖子初始状态为”普通“，现在运营同学把其中的一些帖子区间标记为了”精华“。
### 输入描述
第一行输入两个正整数n,m,k，代表初始帖子列表长度，精华区间的数量，以及运营同学准备截取的长度。

接下来的m行，每行输入两个正整数li,ri，代表第i个左闭右开区间[li,ri)。

1 ≤ k ≤ n ≤ 1000000000

1 ≤ m ≤ 100000

0 ≤ li < ri ≤ n

保证任意两个区间是不重叠的。
### 输出描述
一个正整数，代表最多的精华帖子数量。
### 样例
#### 输入

```text
5 2 3
1 2
3 5
```
#### 输出

```text
2
```

截取连续k个位置，输出其中最多的精华帖子数量。

## 题解

### 思路
精华区间按左闭右开[l,r)计数，长度为r-l；目标是长度k的连续窗口与所有精华区间的总交长度。

总存在一个最优窗口左端对齐某个精华区间左端：若左端在普通区间内，右移到下个精华起点不会损失；若左端在精华区间内部，左移到该区间起点，每多收入一个精华位置，右端至多损失一个，答案不会变差。

排序后做区间长度前缀和。枚举窗口[left,left+k)，二分第一个右端大于窗口右端的区间j，i到j-1都完整覆盖，用前缀和求和；第j段若相交，只加窗口右端减它的左端。

若窗口右端超过n，计数仍只来自已有区间；把窗口左移到n-k不会损失这些末尾覆盖，所以不会高估合法窗口答案。时间O(m log m)，空间O(m)，不逐个展开10^9个位置。

#### Python

```python
import sys
from bisect import bisect_right
def solveTechGuide():
    it=iter(map(int,sys.stdin.buffer.read().split()));n=next(it);m=next(it);k=next(it);segments=sorted((next(it),next(it)) for _ in range(m));ends=[r for l,r in segments];prefix=[0]
    for l,r in segments:prefix.append(prefix[-1]+r-l)
    ans=0
    for i,(left,_) in enumerate(segments):
        right=left+k;j=bisect_right(ends,right);value=prefix[j]-prefix[i]
        if j<m:value+=max(0,right-segments[j][0])
        ans=max(ans,value)
    print(ans)
if __name__=='__main__':solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){FastScanner in=new FastScanner();long n=in.nextLong();int m=in.nextInt();long k=in.nextLong();long[][]a=new long[m][2];for(int i=0;i<m;i++){a[i][0]=in.nextLong();a[i][1]=in.nextLong();}Arrays.sort(a,Comparator.comparingLong(x->x[0]));long[]prefix=new long[m+1];for(int i=0;i<m;i++)prefix[i+1]=prefix[i]+a[i][1]-a[i][0];long ans=0;for(int i=0;i<m;i++){long right=a[i][0]+k;int low=0,high=m;while(low<high){int mid=(low+high)/2;if(a[mid][1]<=right)low=mid+1;else high=mid;}int j=low;long value=prefix[j]-prefix[i];if(j<m)value+=Math.max(0,right-a[j][0]);ans=Math.max(ans,value);}System.out.println(ans);}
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
