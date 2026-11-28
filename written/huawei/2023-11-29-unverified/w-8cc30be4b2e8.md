# 通道资源分配

## 题目

### 题目描述
现有一个硬件加速器资源，可以通过100000个通道对其下发任务。要求设计一种通道资源管理方案，满足：

某个用户需输入-1时。此时资源管理方案分配未使用的最小通道号给用户 当某个用户输入有效的通道号时，此时资源管理方案回收对应通道，允许之后重新分配。

计算经过一段时间后，下次用户申请时，所申请到的通道号，如无未使用的通道，输出-1。

### 输入描述
输入以数组的方式传入历史申请释放情况，分为两行

第一行为数组大小，用例保证输入的数组大小为有效输入次数，小于等于500000次

第二行为数组元素，每个元素以“空格”区分每次申请释放操作，用例保证输入的通道号均为有效通道号[0,99999]。

### 输出描述
下一次申请操作将会申请到的通道号

### 样例
#### 输入

```
8
-1 -1 -1 2 -1 0 -1 -1
```

#### 输出

```
4
```

资源耗尽时申请失败，不改变状态；重复释放已空闲通道按无变化处理。最终输出下一次申请的编号，不执行该次申请。

## 题解

### 思路
用有序集合保存所有空闲通道，初始为0到99999。申请时取集合最小值并删除；释放时插回对应编号。最终只查看当前最小值，不执行额外的删除，集合为空则输出-1。

集合会自动去重，因此重复释放空闲编号不会制造多个相同通道。资源耗尽时，历史申请失败且不改变状态，不能对空容器弹出。

设通道总数C=100000，初始化O(C log C)，每次操作O(log C)，空间O(C)。不能用普通队列尾插来代替有序集合，否则释放的小编号无法优先分配。

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){FastScanner in=new FastScanner();int n=in.nextInt();TreeSet<Integer>free=new TreeSet<>();for(int i=0;i<100000;i++)free.add(i);while(n-->0){int op=in.nextInt();if(op==-1){if(!free.isEmpty())free.pollFirst();}else free.add(op);}System.out.println(free.isEmpty()?-1:free.first());}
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
int solveTechGuide(){int n;cin>>n;set<int>free;for(int i=0;i<100000;i++)free.insert(i);while(n--){int op;cin>>op;if(op==-1){if(!free.empty())free.erase(free.begin());}else free.insert(op);}cout<<(free.empty()?-1:*free.begin())<<"\n";return 0;}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);return solveTechGuide();}
```
