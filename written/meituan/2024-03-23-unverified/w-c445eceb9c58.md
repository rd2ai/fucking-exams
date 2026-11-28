# 01矩阵的平衡2×2区域

## 题目

### 题目描述
小美拿到了一个n行m列的矩阵，她想知道该矩阵有多少个 2*2 的子矩形满足 1 和 0 的数量相等？

### 输入描述
第一行输入两个正整数n,m用空格隔开。

接下来的n行，每行输入一个长度为m的 01 串，用来表示矩阵。

2<=n,m<=100
### 输出描述
一个整数，代表 1 和 0 的数量相等的 2*2 的子矩形数量。
### 样例
#### 输入

```
2 3
110
010
```

#### 输出

```
1
```
#### 样例说明
两个 2*2 的子矩形，只有一个是合法的。

## 题解

### 思路
2×2区域一共4格，0和1数量相同就等价于其中恰好有2个1。枚举左上角，读取这四格求和即可。

不同左上角对应不同区域，即使彼此重叠也分别计数。枚举上界必须给下一行、下一列留出空间，避免越界。时间O(nm)，空间O(nm)用于矩阵。

#### Python

```python
def solveTechGuide():
    n, m = map(int, input().split())
    matrix = []
    for _ in range(n):
        row = list(map(int, input().strip()))
        matrix.append(row)

    count = 0
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if i + 1 <= n and j + 1 <= m:
                res = matrix[i - 1][j - 1] + matrix[i][j - 1] + matrix[i - 1][j] + matrix[i][j]
                if res == 2:
                    count += 1

    print(count)
if __name__ == "__main__":
    solveTechGuide()
```

#### Java

```java
import java.util.Scanner;

public class Main {
 public static void main(String[] args){solveTechGuide(args);}
    public static void solveTechGuide(String[] args) {
        Scanner scanner = new Scanner(System.in);
        int[][] matrix;
        int n, m;
        n = scanner.nextInt();
        m = scanner.nextInt();
        matrix = new int[n + 1][m + 1];

        for (int i = 1; i <= n; i++) {
            String row = scanner.next();
            for (int j = 1; j <= m; j++) {
                matrix[i][j] = Character.getNumericValue(row.charAt(j - 1));
            }
        }

        int count = 0;
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (i + 1 <= n && j + 1 <= m) {
                    int res = matrix[i][j] + matrix[i + 1][j] + matrix[i][j + 1] + matrix[i + 1][j + 1];
                    if (res == 2)
                        count++;
                }
            }
        }

        System.out.println(count);
    }
}
```
