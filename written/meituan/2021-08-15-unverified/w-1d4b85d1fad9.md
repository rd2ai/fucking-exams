# 小美的序列检查

## 题目

### 题目描述
小美给小美一个n个数字构成的数字序列，问小美能不能经过重新排列后形成1到n的排列。

举例：

小美给小美[2, 1, 3]，则可以经过重新排列后构成[1, 2, 3]，这是可行的。

小美给小美[4, 4, 1, 3]，则无法经过重新排列后构成[1, 2, 3, 4]，这是不可行的。

为了防止小美靠运气碰对答案，小美会进行多组询问。

输入描述

第一行是一个数T，表示有T组数据。

对于每组数据：

第一行一个数字n表示小美给出的序列由n个数字构成。

接下来一行n个空格隔开的正整数。

输出描述

对于每组数据，如果可以重新排列后得到1到n的排列，回答一行Yes，如果不可以，回答No

## 题解

### 思路
一个长度为 n 的数组能重排成 1～n，当且仅当所有值都在 1～n 内，且没有重复。

用布尔数组标记已经见过的数。读到越界值或重复值就记为不合法，但仍要读完本组剩余数字，避免影响下一组。

因为共有 n 个位置，若 n 个数全都合法且互不相同，就必然把 1～n 各覆盖一次，无需再逐个查找。

每组时间、空间复杂度均为 O(n)。

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
    static void solveTechGuide(){
        FastScanner sc=new FastScanner();int tests=sc.nextInt();StringBuilder out=new StringBuilder();
        while(tests-->0){int n=sc.nextInt();boolean[] seen=new boolean[n+1];boolean valid=true;
            for(int i=0;i<n;i++){long value=sc.nextLong();if(value<1||value>n){valid=false;continue;}int x=(int)value;if(seen[x])valid=false;seen[x]=true;}
            out.append(valid?"Yes":"No").append('\n');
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
