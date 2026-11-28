# 毕业旅行计划

## 题目

### 题目描述
小字计划一次毕业旅行。从编号为 0 的城市出发，访问其余每座城市恰好一次，最后回到城市 0。

给定城市间的直达票价矩阵 cost，其中 `cost[i][j]` 表示从城市 i 到城市 j 的票价。求整条路线的最小总票价。

### 输入描述
第一行输入城市数 n，满足 `2 ≤ n ≤ 20`。接下来 n 行，每行 n 个非负整数，表示票价矩阵；对角线为 0。

原记录未给出票价上界。实现采用 long，按累计费用小于 `Long.MAX_VALUE / 4` 的范围计算，不假定票价矩阵一定对称。

### 输出描述
输出最小总票价。

### 样例
输入：
```
4
0 2 6 5
2 0 4 4
6 4 0 2
5 4 2 0
```
输出：
```
13
```
一条最优路线为 `0 → 1 → 2 → 3 → 0`，总票价为 `2+4+2+5=13`。

## 题解

### 思路
用状态压缩动态规划，不能按“每次去最近的城市”贪心。

起点固定为 0，只对其余 n−1 座城市编码。`dp[mask][j]` 表示从起点出发，恰好访问 mask 中的城市，并停在城市 j+1 的最小费用。

初始状态：只访问城市 j+1 时，费用为 `cost[0][j+1]`。每次从已访问的末尾城市，转移到一个尚未访问的城市。全部访问后，再加上返回起点的费用，取最小值。

实现使用一维 long 数组保存状态。n=20 时约有 996 万个 long 状态，数组本身约占 76 MiB；原题内存限制缺失，提交前仍需核对。相较按 n 个城市开大量小数组，可减少对象开销，并避免 int 累计费用溢出。

时间复杂度 O(n²·2ⁿ)，空间复杂度 O(n·2ⁿ)。

#### Java 实现

```java
import java.util.Arrays;
import java.util.Scanner;

public class Main {
    static long minimumTourTechGuide(long[][] cost) {
        int n = cost.length;
        if (n == 1) return 0;
        int m = n - 1, states = 1 << m, full = states - 1;
        long inf = Long.MAX_VALUE / 4;
        // 状态只记录起点以外的城市，用一维数组避免大量小数组开销。
        long[] dp = new long[states * m];
        Arrays.fill(dp, inf);
        for (int j = 0; j < m; j++) dp[(1 << j) * m + j] = cost[0][j + 1];
        for (int mask = 1; mask < states; mask++) {
            int remaining = full ^ mask;
            for (int bits = mask; bits != 0; bits &= bits - 1) {
                int last = Integer.numberOfTrailingZeros(bits);
                long current = dp[mask * m + last];
                if (current == inf) continue;
                for (int nextBits = remaining; nextBits != 0; nextBits &= nextBits - 1) {
                    int next = Integer.numberOfTrailingZeros(nextBits);
                    int index = (mask | (1 << next)) * m + next;
                    dp[index] = Math.min(dp[index], current + cost[last + 1][next + 1]);
                }
            }
        }
        long answer = inf;
        for (int last = 0; last < m; last++) {
            answer = Math.min(answer, dp[full * m + last] + cost[last + 1][0]);
        }
        return answer;
    }
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int n = in.nextInt();
        long[][] cost = new long[n][n];
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) cost[i][j] = in.nextLong();
        System.out.println(minimumTourTechGuide(cost));
    }
}
```
