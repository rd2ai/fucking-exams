# 矩形技能消灭怪物的最高分

## 题目

### 题目描述
一款2D游戏，你作为玩家可以释放一个技能，从而摧毁所选中的释放位置AABB[W,H]范围内的所有小怪。现在地图上有N(N ≤ 10000)个怪物，用整数Xi,Yi(其值在[0,4000])表示怪物在地图上的位置，以及该怪物被摧毁可获得对应的分数Vi。将作用范围为[W,H]的技能作用在不同位置，可以获得不同的分数值，请设计程序计算最大的分数值Vm。

### 输入描述
第一行3个正整数为怪物数目N和AABB的长度W、宽度H

接下来N行每行3个正整数，分别为Xi、Yi、Vi
### 输出描述
释放该技能摧毁掉地图上怪物可获得的最大分数
### 样例
#### 输入

```
10 21 21
264 107 123
55 337 226
247 358 376
292 100 198
227 228 215
48 144 195
219 306 183
85 342 265
282 214 363
114 373 286
```

#### 输出

```
376
```

采用整数网格半开覆盖规则：[x,x+W)×[y,y+H)，W、H为正整数且≤10^9，释放位置可在地图外。1≤V_i≤10^5，同坐标怪物分数相加。

## 题解

### 思路
把同一整数坐标上的怪物分数累加。矩形覆盖连续W个横坐标、H个纵坐标，可以用两个方向的定长窗口求最大覆盖和。

从左到右枚举矩形右边界，维护最近W列在每个y位置上的分数columns[y]：加入新列，移出超过宽度的旧列。然后对columns沿y方向做长度H的滑动和，找出当前横向范围的最佳纵向位置。

分数非负，枚举边界处不足W或H的前缀窗口也不会高估：可向地图外补足尺寸；同理超过整个坐标范围的W、H可直接截到4001，不影响覆盖怪物的集合。

坐标0必须计入，不能从1构建前缀时遗漏。设坐标范围为C=4001，时间O(N+C²)，空间O(C²)，主网格用int存分数、累计使用64位。

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){FastScanner in=new FastScanner();int n=in.nextInt(),width=Math.min(in.nextInt(),4001),height=Math.min(in.nextInt(),4001),size=4001;int[]grid=new int[size*size];for(int i=0;i<n;i++){int x=in.nextInt(),y=in.nextInt(),value=in.nextInt();grid[x*size+y]+=value;}long[]columns=new long[size];long answer=0;for(int x=0;x<size;x++){for(int y=0;y<size;y++){columns[y]+=grid[x*size+y];if(x>=width)columns[y]-=grid[(x-width)*size+y];}long value=0;for(int y=0;y<size;y++){value+=columns[y];if(y>=height)value-=columns[y-height];answer=Math.max(answer,value);}}System.out.println(answer);}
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
int solveTechGuide(){int n,width,height;cin>>n>>width>>height;const int size=4001;width=min(width,size);height=min(height,size);vector<int>grid(size*size);for(int i=0;i<n;i++){int x,y,value;cin>>x>>y>>value;grid[x*size+y]+=value;}vector<long long>columns(size);long long answer=0;for(int x=0;x<size;x++){for(int y=0;y<size;y++){columns[y]+=grid[x*size+y];if(x>=width)columns[y]-=grid[(x-width)*size+y];}long long value=0;for(int y=0;y<size;y++){value+=columns[y];if(y>=height)value-=columns[y-height];answer=max(answer,value);}}cout<<answer<<"\n";return 0;}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);return solveTechGuide();}
```
