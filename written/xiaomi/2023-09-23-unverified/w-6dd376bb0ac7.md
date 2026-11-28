# 序列异或

## 题目

### 题目描述
有一个长度无限长的自然数序列 A，下标从0开始。初始时所有数均为0。先进行n次修改，然后进行 m 次查询。每次修改给出三个数l，r，x，将A_l，A_l+1..A_r中的每一个数变成它与x的异或值。每次查询给出一个数字 p表示查询 A_p的值。

### 输入描述
第一行两个整数n，m，意义如上文所述。接下来n行3个整数 l，r，x，意义如上文所述，接下来m行1个整数p，意义如上文所述。对于所有的数据，1<=n，m<=10^4，l<=r，0<=l,r ,

p<=10^18，0<=x<=10^9

### 输出描述
输出m行每行一个整数，表示答案
### 样例
#### 输入

```
2 2
1 5 1
3 7 2
4
6
```

#### 输出

```
3
2
```
#### 样例说明
初始时所有数均为0

第1次修改A1~A5，x为1，则将A1~A5的值修改为和1的异或值，当前序列的为0、1、1、1、1、1、0、0、......

第2次修改A3~A7，x为2，则将A3~A7的值修改为和2的异或值，当前序列的为0、1、1、3、3、3、2、2...... 查询A4和A6的值为3和2。

## 题解

### 思路
异或同一个x两次会抵消，所以区间异或也可以用差分思想：在l处异或x，在r+1处再异或x。从左到右累计事件异或，区间内包含第一次、尚未包含第二次，恰好持续影响[l,r]。

坐标可达10^18，只记录最多2n个事件坐标，不建立完整数组。同一坐标的事件先异或合并，排序后求前缀异或。查询p时，二分最后一个不大于p的事件位置，返回其前缀值；若不存在则为0。

闭区间的退出点必须是r+1。坐标和退出点用64位，10^18+1仍在范围内。时间O(n log n+m log n)，空间O(n)。

#### Python

```python
import sys
from bisect import bisect_right
def solveTechGuide():
    it=iter(map(int,sys.stdin.buffer.read().split()));n=next(it);m=next(it);events={}
    for _ in range(n):
        l=next(it);r=next(it);x=next(it);events[l]=events.get(l,0)^x;events[r+1]=events.get(r+1,0)^x
    positions=sorted(events);prefix=[];value=0
    for p in positions:value^=events[p];prefix.append(value)
    out=[]
    for _ in range(m):
        index=bisect_right(positions,next(it))-1;out.append(str(prefix[index] if index>=0 else 0))
    print('\n'.join(out))
if __name__=='__main__':solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){FastScanner in=new FastScanner();int n=in.nextInt(),m=in.nextInt();TreeMap<Long,Long>events=new TreeMap<>();for(int i=0;i<n;i++){long l=in.nextLong(),r=in.nextLong(),x=in.nextLong();events.merge(l,x,(a,b)->a^b);events.merge(r+1,x,(a,b)->a^b);}long[]pos=new long[events.size()],prefix=new long[events.size()];int k=0;long value=0;for(Map.Entry<Long,Long>e:events.entrySet()){pos[k]=e.getKey();value^=e.getValue();prefix[k++]=value;}StringBuilder out=new StringBuilder();while(m-->0){long p=in.nextLong();int low=0,high=pos.length;while(low<high){int mid=(low+high)/2;if(pos[mid]<=p)low=mid+1;else high=mid;}out.append(low==0?0:prefix[low-1]).append('\n');}System.out.print(out);}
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
