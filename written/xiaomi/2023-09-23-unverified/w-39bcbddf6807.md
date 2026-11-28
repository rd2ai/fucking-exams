# 按顺序打开洞穴门

## 题目

### 题目描述
小米在一片大陆上探险，有一天他发现了一个洞穴，洞穴里面有n道门，打开每道门都需要对应的钥匙，编号为的钥匙能用于打开第i道门，而且只有在打开了第i道门之后，才能打开第i+1道门，一开始只能打开第1道门。幸运的是，小米在外面探索的途中，每天都能发现一把能打开这n道门中其中一道门的钥匙，每天找完钥匙后他都会去打开所有能打开的门。

现在给出他每天找到的钥匙编号，请问每道门分别在哪一天被打开。

### 输入描述
第一行包合一个正整数n，表示门的数量。接下来一行包含n个正整数a1，a2，.，an，其中ai表示第i天他找到的钥匙的编号，能够打开第ai道门，数据保证a1-an为1-n的一个排列。输出描述 输出一行n个数s1，s2，...，sn , 其中si表示第 i 道门在第si天被打开

### 样例
#### 输入

```
5
5 3 1 2 4
```
#### 输出

```
3 4 4 5 5
```
#### 样例说明
到第三天时获得的钥匙为1、3、5，能够打开第1道门，到第四天时为1、2、3、5能继续打开第2和3道门，到第五天时获得了全部钥匙，能打开所有剩下的门。

## 题解

### 思路
保存已经找到的钥匙，并用now指向第一道尚未打开的门。每天加入新钥匙后，只要now的钥匙已拥有，就立即开门并把now加1，直到下一道门缺钥匙。

虽然每天都有while，但now只会从1走到n+1，每道门最多处理一次，所以总时间O(n)，空间O(n)。当天可以连续打开多道门，不必再等一天。

等价地，第i道门的开启日期是1到i号钥匙出现日期的最大值，因为前面所有钥匙到齐是开启这道门的充要条件。

#### Python

```python
def solveTechGuide():
    n = int(input())
    arr = list(map(int, input().split()))
    have = [0] * (n + 1)
    ans = [0] * (n + 1)
    now = 1

    for i in range(n):
        have[arr[i]] += 1
        while now <= n and have[now] > 0:
            ans[now] = i + 1
            now += 1

    print(ans[1], end="")
    for i in range(2, n + 1):
        print(" " + str(ans[i]), end="")
    print()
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
        int[] arr = new int[n];
        for (int i = 0; i < n; i++) {
            arr[i] = scanner.nextInt();
        }

        int[] have = new int[n + 1];
        int[] ans = new int[n + 1];
        int now = 1;

        for (int i = 0; i < n; i++) {
            have[arr[i]]++;
            while (now <= n && have[now] > 0) {
                ans[now] = i + 1;
                now++;
            }
        }

        System.out.print(ans[1]);
        for (int i = 2; i <= n; i++) {
            System.out.print(" " + ans[i]);
        }
        System.out.println();
    }
}
```
