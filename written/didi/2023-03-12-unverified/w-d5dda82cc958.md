# 小滴删数

## 题目

### 题目描述
给你一个由正整数组成的集合， 你需要从中删掉尽可能少的数使得该集合的众数出现次数不超过给定的参数k。
最终你需要输出至少需要删除几个数。

### 输入描述

第一行有两个正整数n,k （1≤k≤n≤100000 ）,代表集合大小。
第二行有n 个正整数，范围在1 到1000000000之间，代表给出的集合。

```text
5 1
1 3 2 2 1
```

### 输出描述
输出一个非负整数，即至少需要从集合中删除几个数才能使得集合中众数的出现次数不超过k。

```text
2
```

## 题解

### 思路
“众数出现次数不超过 k”等价于每一种数的出现次数都不超过 k。

某个数出现 count 次时，至少要删 max(0,count-k) 个；删别的值无法减少它的次数。各个值之间互不影响，因此把所有超出的次数相加就是最少删除数。

用哈希表边读边统计：某个值的次数一旦超过 k，本次出现就需要多删一个。期望时间复杂度 O(n)，空间复杂度 O(不同数的个数)。

#### Python

```python
import sys

def solveTechGuide():
    tokens=iter(map(int,sys.stdin.buffer.read().split()))
    n,k=next(tokens),next(tokens);counts={};answer=0
    for _ in range(n):
        value=next(tokens);counts[value]=counts.get(value,0)+1
        if counts[value]>k:answer+=1
    print(answer)

if __name__=='__main__':solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
    static void solveTechGuide(){
        FastScanner sc=new FastScanner();int n=sc.nextInt(),k=sc.nextInt(),answer=0;
        Map<Integer,Integer> counts=new HashMap<>();
        for(int i=0;i<n;i++){int value=sc.nextInt();int count=counts.getOrDefault(value,0)+1;counts.put(value,count);if(count>k)answer++;}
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
