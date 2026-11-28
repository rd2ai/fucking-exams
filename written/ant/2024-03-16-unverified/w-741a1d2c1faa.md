# 消费打折

## 题目

### 题目描述
众所周知，在一些消费支付的场合中，往往有“支付宝九五折”的优惠。

这天小蚁来到了超市购买物品，一共有n 种物品，每种物品只能购买一个，但有的物品支持优惠活动，有的并不支持。恰好本超市的结账是有“支付宝九五折”优惠的，小蚁的支付宝余额还剩k元，他想知道他仅使用支付宝进行支付的话最多能买几件物品?

### 输入描述
输入包含三行。

 - 第一行两个正整数n, k
 - 第二行包含 n 个正整数， ai 表示每个物品的价格。
 - 第三行是一个长度为n的只含有0和1的字符串，表示每个物品是否支持优惠。(如果是1代表第 i 个物品支持优惠，否则不支持。)

### 输出描述
输出一个整数，表示最多能购买的物品数量
### 样例
#### 输入

```
3 975
1000 500 500
001
```

#### 输出

```
2
```

1≤n≤200000，1≤a_i≤10^9，1≤k≤10^12。折后金额按精确的分结算，不再进行额外舍入。

## 题解

### 思路
目标是件数最多，固定买k件时，选实际价格最小的k件总花费最低。因此先算折后价，再升序购买，下一件超过余额即可停止。

价格与余额都乘100，用整数表示分：原价a元不打折为100a分，九五折为95a分。这样精确处理0.95，不受浮点误差影响。优惠标记是一整行01串，不能按n个整数读。

时间O(n log n)，空间O(n)，金额与乘法用64位。

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){FastScanner in=new FastScanner();int n=in.nextInt();long budget=in.nextLong()*100;long[]price=new long[n];for(int i=0;i<n;i++)price[i]=in.nextLong();String flags=in.next();for(int i=0;i<n;i++)price[i]*=flags.charAt(i)=='1'?95:100;Arrays.sort(price);int answer=0;for(long cost:price){if(cost>budget)break;budget-=cost;answer++;}System.out.println(answer);}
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
int solveTechGuide(){int n;long long budget;cin>>n>>budget;budget*=100;vector<long long>price(n);for(auto&x:price)cin>>x;string flags;cin>>flags;for(int i=0;i<n;i++)price[i]*=flags[i]=='1'?95:100;sort(price.begin(),price.end());int answer=0;for(long long cost:price){if(cost>budget)break;budget-=cost;answer++;}cout<<answer<<"\n";return 0;}
int main(){return solveTechGuide();}
```
