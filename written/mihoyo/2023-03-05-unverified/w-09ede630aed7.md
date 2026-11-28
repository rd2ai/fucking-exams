# 再放置一个皇后

## 题目

### 题目描述
米小游最近在研究 n 皇后问题。 所谓 n 皇后问题，指 n×n 的棋盘中，放置 n 个皇后，满足两两之间不会互相攻击。

每个皇后可以攻击同一行、同一列以及同一 45 度角斜线和 135 度角斜线上的所有其他皇后。

米小游拿到了一个 n×n 的棋盘，目前已经放置了一些皇后，米小游希望再放置一个皇后， 满足所有的皇后不会互相攻击。

你能帮米小游求出有多少种放置方案吗?

### 输入描述
第一行输入一个正整数 n ，代表棋盘大小。

接下来的 n 行，每行输入一个仅由 `.` 和 `*` 组成的字符串，其中 `*` 代表放置了一个皇后， `.` 代表未放置皇后。

保证输入的棋盘中没有两个皇后会互相攻击。1≤n≤1000

```text
3
.*.
...
...
```

### 输出描述
```text
2
```

## 题解

### 思路
已有皇后会占用所在行、列以及两条对角线。先标记这些位置，再枚举棋盘上的每个空格：只有对应的四个标记都未占用时才能放置。

这道题只增加一个皇后，不需要搜索完整的 n 皇后方案。时间复杂度 O(n²)，空间复杂度 O(n²)，其中棋盘占 O(n²)、标记数组占 O(n)。

#### Python

```python
import sys

def solveTechGuide():
    n = int(sys.stdin.readline())
    board = [sys.stdin.readline().strip() for _ in range(n)]
    rows, cols = set(), set()
    diag1, diag2 = set(), set()
    for i in range(n):
        for j in range(n):
            if board[i][j] == '*':
                rows.add(i)
                cols.add(j)
                diag1.add(i - j)
                diag2.add(i + j)
    answer = sum(board[i][j] == '.' and i not in rows and j not in cols
                 and i - j not in diag1 and i + j not in diag2
                 for i in range(n) for j in range(n))
    print(answer)

if __name__ == '__main__':
    solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
    static void solveTechGuide() {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        String[] board = new String[n];
        boolean[] rows = new boolean[n], cols = new boolean[n];
        boolean[] diag1 = new boolean[2*n], diag2 = new boolean[2*n];
        for (int i = 0; i < n; i++) {
            board[i] = sc.next();
            for (int j = 0; j < n; j++) if (board[i].charAt(j) == '*') {
                rows[i] = cols[j] = diag1[i-j+n] = diag2[i+j] = true;
            }
        }
        int answer = 0;
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) {
            if (board[i].charAt(j) == '.' && !rows[i] && !cols[j]
                && !diag1[i-j+n] && !diag2[i+j]) answer++;
        }
        System.out.println(answer);
    }
}
```
