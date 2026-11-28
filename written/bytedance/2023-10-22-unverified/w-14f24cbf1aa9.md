# 前缀和之和构造数组

## 题目

### 题目描述
给定两个正整数n，x，小字希望你构造一个长度为n的数组，满足 ∑（n,i=1）sum(i) = x。

sum(i)即数组的前i项之和。换言之，小字希望你构造一个长度为n的数组满足，n个前缀和之和等于x。

要求数组的元素仅由1和2组成。

### 输入描述
两个正整数n，x
1<=n<=10^5
1<=x<=10^18
### 输出描述
如果无解，请输出-1。
否则输出n个正整数，每个正整数为1或者2。有多解时输出任意即可
### 样例
#### 输入

```
3 8
```

#### 输出

```
1 2 1
```

## 题解

### 思路
第i个元素会出现在第i到第n个前缀和中，贡献系数为n-i+1。全填1时前缀和之和为base=n(n+1)/2，全填2时为2base，因此x必须落在这一区间。

把某一位从1改为2，会额外增加它的系数。问题转为从1、2、…、n这些互不重复的系数中选若干个，使其和为x-base。

从n到1贪心，当前系数不超过剩余目标就选择。因为1到w-1能组成0到w(w-1)/2的每个整数，这组连续系数没有缺口；若目标≥w，选w后仍在剩余系数的可达范围内，否则跳过。因此任意合法x都能构造出来。

系数w对应原数组从左到右的位置，选它输出2，否则1。时间O(n)，输出空间O(n)，范围判断全用整数和64位。

#### Python

```python
import sys
def solveTechGuide():
    n,x=map(int,sys.stdin.buffer.read().split());base=n*(n+1)//2
    if not base<=x<=2*base:print(-1);return
    extra=x-base;out=[]
    for weight in range(n,0,-1):
        if weight<=extra:out.append(2);extra-=weight
        else:out.append(1)
    print(*out)
if __name__=='__main__':solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){FastScanner in=new FastScanner();int n=in.nextInt();long x=in.nextLong(),base=(long)n*(n+1)/2;if(x<base||x>2*base){System.out.println(-1);return;}long extra=x-base;StringJoiner out=new StringJoiner(" ");for(int weight=n;weight>=1;weight--){if(weight<=extra){out.add("2");extra-=weight;}else out.add("1");}System.out.println(out);}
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
