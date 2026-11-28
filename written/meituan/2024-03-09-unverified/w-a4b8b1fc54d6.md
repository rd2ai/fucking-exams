# 未知数组元素的求和询问

## 题目

### 题目描述
小美拿到了一个由正整数组成的数组，但其中有一些元素是未知的（用 0 来表示）。

现在小美想知道，如果那些未知的元素在区间[l,r]范围内随机取值的话，数组所有元素之和的最小值和最大值分别是多少？

共有q次询问。

### 输入描述
第一行输入两个正整数n,q，代表数组大小和询问次数。

第二行输入n个整数ai，其中如果输入ai的为 0，那么说明ai是未知的。

接下来的q行，每行输入两个正整数l,r，代表一次询问。

### 输出描述
输出q行，每行输出两个正整数，代表所有元素之和的最小值和最大值。

### 样例
#### 输入

```
3 2
1 0 3
1 2
4 4
```

#### 输出

```
5 6
8 8
```
#### 样例说明
只有第二个元素是未知的。
第一次询问，数组最小的和是 1+1+3=5，最大的和是 1+2+3=6。
第二次询问，显然数组的元素和必然为 8。

1≤n,q≤100000，0≤a_i≤10^9，1≤l≤r≤10^9。每次询问独立，0仅代表未知，不是已知数值。

## 题解

### 思路
把已知元素之和记为known，未知位置数量记为cnt。每个未知数都可独立取[l,r]中的任意整数，因此最小总和在它们全取l时得到，最大在它们全取r时得到。

答案分别是known+cnt×l、known+cnt×r。无需模拟随机取值，也不是求期望；每次询问独立，不会将未知位置永久赋值。没有未知数时两端都等于known。

预处理O(n)，每次查询O(1)，额外空间O(1)，不计输出。已知和与乘积使用64位。

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){FastScanner in=new FastScanner();int n=in.nextInt(),q=in.nextInt();long known=0,unknown=0;for(int i=0;i<n;i++){long a=in.nextLong();if(a==0)unknown++;else known+=a;}StringBuilder out=new StringBuilder();while(q-->0){long l=in.nextLong(),r=in.nextLong();out.append(known+unknown*l).append(' ').append(known+unknown*r).append('\n');}System.out.print(out);}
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

#### C++

```cpp
#include <bits/stdc++.h>
using namespace std;
int solveTechGuide(){int n,q;cin>>n>>q;long long known=0,unknown=0;for(int i=0;i<n;i++){long long x;cin>>x;if(x==0)unknown++;else known+=x;}while(q--){long long l,r;cin>>l>>r;cout<<known+unknown*l<<' '<<known+unknown*r<<"\n";}return 0;}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);return solveTechGuide();}
```
