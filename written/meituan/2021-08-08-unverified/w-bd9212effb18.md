# 左侧严格前驱的加权和

## 题目

### 题目描述
给定长度为 n 的正整数序列 A。prev[i] 表示 A[i] 左侧严格小于 A[i] 的最大元素值；若不存在，则为 0。

求 Σ i×prev[i]，下标 i 从 1 开始。

### 输入描述
第一行 n，第二行 n 个整数。1≤n≤100000，1≤A[i]≤100000。

### 输出描述
输出一个整数，表示答案。

### 示例
输入：
```text
5
1 6 3 3 8
```
输出：
```text
39
```
说明：prev 依次为 0、1、1、1、6，故答案为 0+2+3+4+30=39。

## 题解

### 思路
遍历到 A[i] 时，用有序集合保存它左侧已经出现过的值。查询集合中严格小于 A[i] 的最大值，乘上当前的 1 基下标 i，计入答案，再把 A[i] 插入集合。

必须先查询再插入，并且查询的是严格前驱：Java 用 TreeSet.lower，C++ 用 lower_bound 找到第一个不小于当前值的位置，再在存在前驱时后退一步。

同一个值出现多次不影响最大前驱，所以普通集合足够，不需要保存频次。乘积与总和用 64 位整数。时间复杂度 O(n log n)，空间复杂度 O(n)。

#### C++

```cpp
#include <iostream>
#include <set>
using namespace std;
void solveTechGuide(){
    int n;cin>>n;set<int> seen;long long answer=0;
    for(int i=1;i<=n;i++){
        int value;cin>>value;auto it=seen.lower_bound(value);
        if(it!=seen.begin()){--it;answer+=1LL*i*(*it);}
        seen.insert(value);
    }
    cout<<answer<<'\n';
}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);solveTechGuide();}
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
    static void solveTechGuide(){
        FastScanner sc=new FastScanner();int n=sc.nextInt();TreeSet<Integer> seen=new TreeSet<>();long answer=0;
        for(int i=1;i<=n;i++){int value=sc.nextInt();Integer previous=seen.lower(value);if(previous!=null)answer+=(long)i*previous;seen.add(value);}
        System.out.println(answer);
    }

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
