# 排列区间计数

## 题目

### 题目描述

小度拿到了一个排列，她想知道有多少区间满足，区间内部的数构成一个排列?

排列的定义: 1到k ，每个数都出现过且恰好出现1次，被称为一个长度为k的排列。

例如 [2,1,3]、[4,3,2,1]都是排列。

### 输入描述

有多组数据，首先输入一个正整数T ，表示有 T组数据。

每组数据的第一行输入一个正整数n ，代表排列的大小。

每组数据的第二行输入n个正整数ai，代表小度拿到的排列。

```text
2
5
1 2 3 4 5
5
2 1 5 3 4
```

### 输出描述
```text
5
3
```

### 说明
第一组数据，[1]，[1,2]，[1,2,3],[1,2,3,4],[1,2,3,4,5]共有5个排列。

第二组数据，[2,1]，[1]，[2,1,5,3,4]共有3个排列。

## 题解

### 思路
一个合法区间要恰好由1到k组成，里面既不能缺数，也不能混进更大的数。先记下排列中每个值的位置，再按1、2、…、n的顺序逐个加入。

加入1到k后，维护这些数最左的位置left、最右的位置right。k个不同数都在这个包围区间内，若right−left+1恰好等于k，就说明中间没有多余位置，区间恰好由这k个数组成；长度大于k时，则一定夹着其他数。

例如排列[2,1,3]：加入1时得到长度1；加入2后包围区间为[1,2]，长度2；加入3后长度3，三个k都各贡献一个合法区间。每个k只需更新两端，时间、空间均为O(n)。

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
    static void solveTechGuide() {
        FastScanner sc = new FastScanner();
        int tests = sc.nextInt();
        StringBuilder out = new StringBuilder();
        while (tests-- > 0) {
            int n = sc.nextInt();
            int[] position = new int[n + 1];
            for (int i = 0; i < n; i++) position[sc.nextInt()] = i;
            int left = n, right = -1, answer = 0;
            for (int k = 1; k <= n; k++) {
                left = Math.min(left, position[k]);
                right = Math.max(right, position[k]);
                if (right - left + 1 == k) answer++;
            }
            out.append(answer).append('\n');
        }
        System.out.print(out);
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
