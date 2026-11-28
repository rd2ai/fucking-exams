# 智能仓储机器人的能耗评估

## 题目

### 题目描述

给定一排箱子的重量，每次只能交换相邻的两个箱子，消耗 1 单位电量。要把它们按重量非降序排好，求最少电量。重量可以相同。

### 输入描述

第一行是箱子数量 n（1 ≤ n ≤ 10^5）。第二行有 n 个整数 W[i]（0 ≤ W[i] ≤ 10^9）。

### 输出描述

输出一个整数，表示最少交换次数。

### 样例

#### 样例1

输入

```text
3
2 2 1
```

输出

```text
2
```

把最后的 1 向左交换两次，得到 1 2 2。两个 2 不用互换。

## 题解

### 解题思路

数一下有多少对箱子是「前面的比后面的重」，每对就是一个逆序对。交换一对相邻且逆序的箱子，正好少一个逆序对。一直交换到排好序，次数就是原来的逆序对数。

Java 用归并排序计数。合并两段时，如果右段当前元素更小，左段剩下的元素都比它大，可以一次加上剩余个数。相等时先取左边。Python 则从右往左用树状数组数更轻的箱子，先把重量映射为排序名次。

Java 的交换次数用 long 保存，例如 100000 个元素完全逆序时，答案是 4999950000。

### 复杂度

两种实现的时间都是 O(n log n)，额外空间都是 O(n)。

### 参考代码

```java
import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws Exception {
        solveTechGuide();
    }

    static void solveTechGuide() throws IOException {
        TechGuideReader in = new TechGuideReader();
        int n = in.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = in.nextInt();
        System.out.println(count(a, new int[n], 0, n));
    }

    static long count(int[] a, int[] temp, int left, int right) {
        if (right - left <= 1) return 0;
        int mid = (left + right) >>> 1;
        long ans = count(a, temp, left, mid) + count(a, temp, mid, right);
        int i = left, j = mid, k = left;
        while (i < mid && j < right) {
            if (a[i] <= a[j]) {
                temp[k++] = a[i++];
            } else {
                ans += mid - i;
                temp[k++] = a[j++];
            }
        }
        while (i < mid) temp[k++] = a[i++];
        while (j < right) temp[k++] = a[j++];
        System.arraycopy(temp, left, a, left, right - left);
        return ans;
    }

    static class TechGuideReader {
        private final InputStream in = new BufferedInputStream(System.in);

        long nextLong() throws IOException {
            int ch;
            do { ch = in.read(); } while (ch >= 0 && ch <= 32);
            if (ch < 0) throw new EOFException();
            int sign = 1;
            if (ch == '-') { sign = -1; ch = in.read(); }
            long value = 0;
            while (ch > 32) {
                value = value * 10 + ch - '0';
                ch = in.read();
            }
            return value * sign;
        }

        int nextInt() throws IOException { return (int) nextLong(); }
    }
}
```

```python
import sys
from bisect import bisect_left

def solveTechGuide():
    n, *weights = map(int, sys.stdin.buffer.read().split())
    values = sorted(set(weights))
    bit = [0] * (len(values) + 1)
    answer = 0
    for weight in reversed(weights):
        rank = bisect_left(values, weight) + 1
        i = rank - 1
        while i:
            answer += bit[i]
            i -= i & -i
        i = rank
        while i < len(bit):
            bit[i] += 1
            i += i & -i
    print(answer)

if __name__ == "__main__":
    solveTechGuide()
```
