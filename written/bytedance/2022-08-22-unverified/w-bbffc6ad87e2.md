# 最小子串和

## 题目

### 题目描述
小字写下一个长度为 n 的 01 字符串 s。把每个长度为 2 的连续子串看成一个十进制数，再将这些数相加，得到字符串的子串和。例如，`01` 表示 1，`10` 表示 10。

小字最多可以交换 k 次相邻字符，也可以不交换。求操作后最小的子串和。

例如，`010001` 的子串和是 `1 + 10 + 0 + 0 + 1 = 12`。

### 输入描述
第一行输入测试组数 t。每组先输入 n、k，再输入字符串 s。

s 只包含 `0` 和 `1`，长度为 n；n 为正整数，k 为非负整数。原记录未提供规模上界。

### 输出描述
每组输出一行，表示最小子串和。n 为 1 时没有长度为 2 的子串，结果为 0。

### 整理样例
输入：
```
3
6 0
010001
6 1
010001
3 1
010
```
输出：
```
12
11
1
```
第二组把前面的 `1` 向左交换一次，得到 `100001`；第三组变成 `001`。

## 题解

### 思路
设字符串中有 c 个 `1`。当 n≥2 时，每个中间位置的 `1` 贡献 11，首位只贡献 10，末位只贡献 1，因此总和为：

`11 × c - 首位是否为1 - 10 × 末位是否为1`。

`1` 的总数不会变，只需要争取两个端点的收益。

1. 优先把最右侧的 `1` 移到末位，代价是它到末位的距离，可减少 10。
2. 若还有另一个 `1`，再检查剩余次数能否把最左侧的 `1` 移到首位，可再减少 1。
3. 末位收益无法取得时，仍可单独争取首位收益。

有多个 `1` 时，移动最右侧的 `1` 不会改变最左侧 `1` 的位置。只有一个 `1` 时不能同时取得两个端点的收益。n=1、全为 0 时直接返回 0。

时间复杂度 O(n)，额外空间 O(1)，不计输入字符串。结果和交换次数使用 long。

#### Java 实现

```java
import java.util.Scanner;

public class Main {
    static long minimumSumTechGuide(String s, long k) {
        int n = s.length(), ones = 0, first = -1, last = -1;
        for (int i = 0; i < n; i++) {
            if (s.charAt(i) == '1') {
                ones++;
                if (first == -1) first = i;
                last = i;
            }
        }
        if (n <= 1 || ones == 0) return 0;
        long answer = 11L * ones;
        long toRight = n - 1L - last;
        if (toRight <= k) {
            answer -= 10;
            k -= toRight;
            // 只有一个 1 时，不能同时把它放在两个端点。
            if (ones == 1) return answer;
        }
        if (first <= k) answer--;
        return answer;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int t = in.nextInt();
        StringBuilder out = new StringBuilder();
        while (t-- > 0) {
            int n = in.nextInt();
            long k = in.nextLong();
            String s = in.next();
            if (n != s.length()) throw new IllegalArgumentException("length mismatch");
            out.append(minimumSumTechGuide(s, k)).append('\n');
        }
        System.out.print(out);
    }
}
```
