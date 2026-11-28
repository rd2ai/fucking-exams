# 流星

## 题目

### 题目描述
小美记录了 n 颗流星的出现时间和消失时间。第 i 颗流星在闭区间 `[s_i, t_i]` 内可见，包括两个端点。

只考虑整数时刻。求某个时刻最多能同时看到多少颗流星，以及达到这个最大值的整数时刻共有多少个。

### 输入描述
第一行输入 n。第二行输入 n 个出现时间，第三行输入 n 个消失时间。

`1 ≤ n ≤ 100000`，`1 ≤ s_i ≤ t_i ≤ 10^9`。

### 输出描述
输出两个整数：最大可见流星数、达到最大值的整数时刻数。

### 样例
输入：
```
3
2 1 5
6 3 7
```
输出：
```
2 4
```
时刻 2、3、5、6 都能同时看到两颗流星，因此有 4 个最佳时刻。这里统计的是时刻数量，不是连续区间的段数。

## 题解

### 思路
闭区间 `[s,t]` 对差分事件的贡献为：s 处加 1，t+1 处减 1。

时间坐标最大为 10^9，不能按坐标大小开数组。将事件按时间排序，合并同一时间的变化。相邻事件位置 x、y 之间，可见数量保持不变，对应 y−x 个整数时刻。

扫描时维护当前可见数、最大可见数和最佳时刻总数。遇到更大的可见数时重置总数；遇到相同最大值时累加区间长度。

Java 使用 TreeMap，不能用 HashMap 的遍历顺序做前缀累加。Python 对事件位置排序后扫描。

时间复杂度 O(n log n)，空间复杂度 O(n)。时间坐标和最佳时刻数量在 Java 中使用 long。

#### Python 实现

```python
import sys
from collections import defaultdict

def meteor_peak_TechGuide(starts, ends):
    events = defaultdict(int)
    for left, right in zip(starts, ends):
        events[left] += 1
        events[right + 1] -= 1
    points = sorted(events)
    current = best = ways = 0
    for i in range(len(points) - 1):
        current += events[points[i]]
        width = points[i + 1] - points[i]
        if current > best:
            best, ways = current, width
        elif current == best:
            ways += width
    return best, ways

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    print(*meteor_peak_TechGuide(data[1:1+n], data[1+n:1+2*n]))

if __name__ == '__main__':
    main()
```

#### Java 实现

```java
import java.io.*;
import java.util.*;

public class Main {
    static long[] meteorPeakTechGuide(long[] starts, long[] ends) {
        TreeMap<Long, Integer> events = new TreeMap<>();
        for (int i = 0; i < starts.length; i++) {
            events.merge(starts[i], 1, Integer::sum);
            events.merge(ends[i] + 1, -1, Integer::sum);
        }
        long previous = 0, ways = 0;
        int current = 0, best = 0;
        boolean first = true;
        for (Map.Entry<Long, Integer> event : events.entrySet()) {
            long position = event.getKey();
            if (!first) {
                long width = position - previous;
                if (current > best) { best = current; ways = width; }
                else if (current == best) ways += width;
            }
            current += event.getValue();
            previous = position;
            first = false;
        }
        return new long[]{best, ways};
    }
    public static void main(String[] args) throws Exception {
        FastScanner in = new FastScanner();
        int n = (int) in.nextLong();
        long[] starts = new long[n], ends = new long[n];
        for (int i = 0; i < n; i++) starts[i] = in.nextLong();
        for (int i = 0; i < n; i++) ends[i] = in.nextLong();
        long[] answer = meteorPeakTechGuide(starts, ends);
        System.out.println(answer[0] + " " + answer[1]);
    }
    static class FastScanner {
        private final InputStream in = System.in;
        private final byte[] buffer = new byte[65536];
        private int position, length;
        int read() throws IOException {
            if (position >= length) { length = in.read(buffer); position = 0; if (length < 0) return -1; }
            return buffer[position++];
        }
        long nextLong() throws IOException {
            int c; do { c = read(); } while (c <= 32 && c != -1);
            if (c == -1) throw new EOFException();
            long value = 0;
            while (c > 32) { value = value * 10 + c - '0'; c = read(); }
            return value;
        }
    }
}
```
