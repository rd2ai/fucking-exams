# 双色球

## 题目

### 题目描述
小红有一个神奇的袋子和一堆编号为1到n的球。每个球都被涂成了红色或者蓝色，且这些球的表面上都分别写着一个数字。

当红球在袋子里的时候，每过去一秒上面的数字就会增加1，蓝球上的数字则会减少1。

小红会时不时向袋子里放入球或取出球，并且他想知道某些时刻袋子中球上写的数字之和。、
### 输入描述

第一行有一个正整数n(1<=n<=5000)，代表小红有几个球。

第二行有n个范围在[-1000000,1000000]内的整数，第i个代表编号为1到n的球上写的数。

第三行是一个长度为n的仅由`R`和`B`构成的字符串，第i个字母代表编号为i的球是红色(R)或蓝色(B)

第四行有一个正整数m(1<=m<=100000)，代表小红进行了几次操作。

第五行有m个递增的正整数，第i个代表小红进行的第i次操作时间点。每个时间点小红只会进行至多一次操作。时间点的范围在[1,1000000000]内。

第六行有m个整数，第i个代表小红进行的操作。0为询问当前时间点袋中球上的数字之和，正数x代表放入了编号为x的球，负数-x代表取出了编号为x的球。

最开始袋子是空的。 你可以认为球上的数字变化均发生在时间点之前，而每次操作均发生在时间点之后。输入保证操作合法。

### 输出描述
设小红进行了k次询问。你需要在一行中先输出k，然后输出k个数，第i个代表第i次询问的答案。

题目保证小红进行过至少一次询问。
### 样例
#### 输入

```text
3
-5 4 6
RBR
9
1 2 3 4 5 6 8 13 14
1 3 0 2 -3 0 -1 0 -2
```

#### 输出

```text
3 4 2 -5
```

## 题解

### 思路
不用逐秒更新每个球，只维护袋中总和total与变化速率rate=红球数−蓝球数。从上次操作到当前经过dt秒，先令total+=rate×dt，再执行当前操作。

放入球时，把它上次离袋时的数值加到total，记录本次入袋时间，并调整rate。取出时，先用“入袋时数值±停留时间”算出当前值，从total中减去，再保存该值，供以后重新放入使用。球在袋外不变化。

先推进时间、再处理操作，正好符合题目的时间先后约定。每次操作O(1)，总时间O(n+m)，空间O(n+m)，总和和时间乘积必须使用64位。

不能把取出视为恢复最初数字；同一球多次进出时，其先前累计的变化仍保留。

#### Python

```python
import sys
def solveTechGuide():
    tokens=iter(sys.stdin.buffer.read().split());n=int(next(tokens));value=[int(next(tokens)) for _ in range(n)];color=next(tokens).decode();m=int(next(tokens));times=[int(next(tokens)) for _ in range(m)];ops=[int(next(tokens)) for _ in range(m)]
    entered=[0]*n;total=0;rate=0;previous=0;out=[]
    for t,op in zip(times,ops):
        total+=rate*(t-previous)
        if op==0:out.append(total)
        else:
            u=abs(op)-1;sign=1 if color[u]=='R' else -1
            if op>0:total+=value[u];entered[u]=t;rate+=sign
            else:
                value[u]+=sign*(t-entered[u]);total-=value[u];rate-=sign
        previous=t
    print(len(out),*out)
if __name__=='__main__':solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){FastScanner in=new FastScanner();int n=in.nextInt();long[]value=new long[n],entered=new long[n];for(int i=0;i<n;i++)value[i]=in.nextLong();String color=in.next();int m=in.nextInt();long[]times=new long[m];int[]ops=new int[m];for(int i=0;i<m;i++)times[i]=in.nextLong();for(int i=0;i<m;i++)ops[i]=in.nextInt();long total=0,rate=0,previous=0;List<Long>out=new ArrayList<>();for(int i=0;i<m;i++){long t=times[i];int op=ops[i];total+=rate*(t-previous);if(op==0)out.add(total);else{int u=Math.abs(op)-1,sign=color.charAt(u)=='R'?1:-1;if(op>0){total+=value[u];entered[u]=t;rate+=sign;}else{value[u]+=sign*(t-entered[u]);total-=value[u];rate-=sign;}}previous=t;}StringBuilder s=new StringBuilder().append(out.size());for(long x:out)s.append(' ').append(x);System.out.println(s);}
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
