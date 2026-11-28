# 01串的连续段权值之和

## 题目

### 题目描述
小字定义一个字符串的权值为:极长“连续段”的数量。所谓极长“连续段”，指尽可能长的一段字符全部相同的连续子串。例如,"1100111"共有3个连续段:"11"、"00”和"111”，所以权值为 3。

现在小字拿到了一个01串，小字希望你帮她求出所有子串的权值之和。

### 输入描述
第一行输入一个正整数n，代表字符串的长度。

第二行输入一个长度为n，且仅由‘0’和‘1’两种字符组成的字符串。

1<=n<=200000

### 输出描述
一个正整数，代表所有子串的权值之和。
### 样例
#### 输入

```
4
1101
```

#### 输出

```
17
```
#### 样例说明
4个长度为1的子串的权值均为1。

长度为2的子串中，”11"的权值为1，”10”和”01”的权值均为2。

长度为3的子串中，”110"的权值为2，"101”的权值为3。

长度为4的子串”1101”的权值为3。

总权值为1*4+1+2+2+2+3+3=17

## 题解

### 思路
每个非空子串至少有1段；子串内部每出现一处相邻字符不同，段数就再加1。因此先给全部n(n+1)/2个子串各贡献1。

再枚举原串中不同字符的分界。若分界左侧有i个字符、右侧有n-i个字符，包含它的子串可以在左侧任选起点、右侧任选终点，共i(n-i)个，每个额外贡献1。

答案就是n(n+1)/2+Σ分界i(n-i)。同一个子串有多个分界时会多次贡献，恰好等于它增加的段数，不需要去重。时间O(n)，额外空间O(1)，不计输入，答案使用64位。

#### Python

```python
def solveTechGuide():
    n = int(input())
    s = '0' + input()
    ans = 0

    for i in range(2, n + 1):
        if s[i] != s[i - 1]:
            ans = ans + 1 * (i - 1) * (n - i + 1)

    print(ans + 1 * n * (n + 1) // 2)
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
        char[] s = new char[n + 1];
        s[0] = '0';  // Dummy character at index 0
        String input = scanner.next();
        input.getChars(0, n, s, 1);
        long ans = 0;

        for (int i = 2; i <= n; i++) {
            if (s[i] != s[i - 1]) {
                ans = ans + 1L * (i - 1) * (n - i + 1);
            }
        }

        System.out.println(ans + 1L * n * (n + 1) / 2);
    }
}
```
