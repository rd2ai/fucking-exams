# 建筑影响范围的点查询

## 题目

### 题目描述
在《无尽的拉格朗日》中，有许多不同的星系建筑物。每个星系建筑物的等级不同，带来的影响力也不同。

已知宇宙可以抽象为一个无穷大的平面直角坐标系，现在给定了每个星系建筑物的所在坐标(xi,yi)和它的影响力ri，距离其切比雪夫距离不超过ri的所有点都会被它影响。

所谓切比雪夫距离，即横坐标、纵坐标差的绝对值的最大值。即若(x0,y0)这个点满足max(|x0 -xi|,|y0 -yi|) ≤ r_i，则该点会被第i个建筑影响。

现在小易有多次询问，每次询问一个坐标，他想知道这个坐标会被多少个建筑影响到?

### 输入描述
第一行输入一个正整数 ( n )，代表星系建筑物的数量。

接下来的 ( n ) 行，每行输入三个整数 ( x_i, y_i, r_i )，代表第 ( i ) 个星系建筑物的坐标和影响力半径。

然后输入一个正整数 ( q )，代表询问的次数。

接下来 ( q ) 行，每行输入两个整数 ( x_0, y_0 )，代表一次询问的坐标。

1<=n,q<=10^5

-500<=xi,yi,x0,y0<=500

1<=ri<=500

### 输出描述
输出q行，每行输出一个整数，表示询问的坐标被多少个建筑影响。

### 样例
#### 输入

```
3
1 2 3
-1 -2 1
0 0 10
2
1 5
-8 -8
```

#### 输出

```
2
1
```
#### 样例说明
(1, 5)这个坐标会被第一个和第三个建筑影响到。(-8,-8)这个坐标只会被第三个建筑影响到。

## 题解

### 思路
切比雪夫距离不超过r，等价于横坐标位于[x−r,x+r]且纵坐标位于[y−r,y+r]，所以每个建筑影响一个轴对齐的闭矩形。

用二维差分给整个矩形加1：左上角加1，右边界外一列减1，下边界外一行减1，右下外角加1。处理完所有建筑，再做二维前缀和，恢复每个整数坐标的覆盖次数。

坐标可能为负，统一偏移1010。建筑中心在[−500,500]，半径最多500，影响端点在[−1000,1000]，再加边界外一格也在2020数组内。闭边界上的点要计入覆盖，不能把x+r或y+r本身排除。

每个查询直接查表O(1)。设固定网格边长为S=2020，总时间O(n+S²+q)，空间O(S²)，不需要对每个查询重新遍历建筑。

#### Python

```python
def insertTechGuide(diff, x1, y1, x2, y2, c):
    diff[x1][y1] += c
    diff[x1][y2 + 1] -= c
    diff[x2 + 1][y1] -= c
    diff[x2 + 1][y2 + 1] += c

def solveTechGuide():
    import sys
    input = sys.stdin.read
    data = input().split()

    n = int(data[0])
    index = 1

    N = 2020
    diff = [[0] * N for _ in range(N)]

    for _ in range(n):
        x = int(data[index])
        y = int(data[index + 1])
        c = int(data[index + 2])
        index += 3
        x += 1010  # 将坐标偏移到正数范围
        y += 1010
        insertTechGuide(diff, x - c, y - c, x + c, y + c, 1)

    for i in range(1, N):
        for j in range(1, N):
            diff[i][j] += diff[i - 1][j] + diff[i][j - 1] - diff[i - 1][j - 1]

    q = int(data[index])
    index += 1

    results = []
    for _ in range(q):
        x = int(data[index])
        y = int(data[index + 1])
        index += 2
        x += 1010  # 将查询坐标偏移到正数范围
        y += 1010
        results.append(str(diff[x][y]))

    print("\n".join(results))

if __name__ == "__main__":
    solveTechGuide()
```

#### Java

```java
import java.util.Scanner;

public class Main {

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

 public static void main(String[] args){solveTechGuide(args);}
    private static final int N = 2020;
    private static int[][] diff = new int[N][N];

    private static void insertTechGuide(int x1, int y1, int x2, int y2, int c) {
        diff[x1][y1] += c;
        diff[x1][y2 + 1] -= c;
        diff[x2 + 1][y1] -= c;
        diff[x2 + 1][y2 + 1] += c;
    }

    public static void solveTechGuide(String[] args) {
        FastScanner scanner = new FastScanner();
        int n = scanner.nextInt();

        // 处理每个建筑物，记录影响范围
        for (int i = 0; i < n; i++) {
            int x = scanner.nextInt();
            int y = scanner.nextInt();
            int c = scanner.nextInt();
            x += 1010;
            y += 1010;
            insertTechGuide(x - c, y - c, x + c, y + c, 1);
        }

        // 计算前缀和
        for (int i = 1; i < N; i++) {
            for (int j = 1; j < N; j++) {
                diff[i][j] += diff[i - 1][j] + diff[i][j - 1] - diff[i - 1][j - 1];
            }
        }

        int q = scanner.nextInt();
        for (int i = 0; i < q; i++) {
            int x = scanner.nextInt();
            int y = scanner.nextInt();
            x += 1010;
            y += 1010;
            System.out.println(diff[x][y]);
        }
    }
}
```
