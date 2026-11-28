# 走环形公路

## 题目

### 题目描述
有一个环形的公路，上面共有n站，现在给定了顺时针第i站到第i+1站之间的距离（特殊的，也给出了第n站到第1站的距离）。小美想沿着公路第x站走到第y站，她想知道最短的距离是多少？
### 输入描述
第一行输入一个正整数n，代表站的数量。第二行输入n个正整数ai，前n-1个数代表顺时针沿着公路走，i站到第i+1站之间的距离；最后一个正整数代表顺时针沿着公路走，第n站到第1站的距离。· 第三行输入两个正整数x和y，代表小美的出发地和目的地。
### 输出描述
一个正整数，代表小美走的最短距离。
#### 输入

```text
3
1 2 2
2 3
```
#### 输出

```text
2
```

## 题解

### 思路
正距离的环上，从x到y只有顺时针、逆时针两条不绕圈的简单路线。交换端点使x≤y，先累计第x段到第y-1段得到一侧距离d，另一侧就是整个环长total-d，取较小值。

站点从1编号，而Python数组从0编号，第i段要访问nums[i-1]，不能直接使用i。x=y时不需要走路，答案为0。时间O(n)，空间O(n)，环长和距离用64位。

#### Python

```python
def solveTechGuide():
    n = int(input())
    nums = list(map(int, input().split()))
    sum_dist = 0
    ans = 0

    for i in range(n):
        sum_dist += nums[i]

    x, y = map(int, input().split())
    if x > y:
        x, y = y, x

    for i in range(x, y):
        ans += nums[i - 1]

    ans = min(ans, sum_dist - ans)
    print(ans)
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
        int n = scanner.nextInt();
        long[] nums = new long[n + 1];
        long sumDist = 0;
        long ans = 0;

        for (int i = 1; i <= n; i++) {
            nums[i] = scanner.nextLong();
            sumDist += nums[i];
        }

        int x = scanner.nextInt();
        int y = scanner.nextInt();
        if (x > y) {
            int temp = x;
            x = y;
            y = temp;
        }

        for (int i = x; i < y; i++) {
            ans += nums[i];
        }

        ans = Math.min(ans, sumDist - ans);
        System.out.println(ans);
    }
}
```
