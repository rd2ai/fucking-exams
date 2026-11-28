# 重排组成 Baidu

## 题目

### 题目描述
小度拿到了一个字符串，她想知道这个字符串能否通过重新排列组成Baidu字符串?

注:必须大小写完全相同。共有t组询问。

### 输入描述
第一行输入一个正整数t代表询问次数，接下来t行，每行输入一个仅包含英文字母的字符串，所有字符串长度之和保证不超过200000

```text
4
Baidu
baidu
Baidu
bbdu
```

### 输出描述
对于每次询问，输出一行答案，可以满足要求则输出Yes，否则No

```text
Yes
No
Yes
No
```

## 题解

### 思路
重新排列只能改变顺序，不能增加或删除字符。目标 Baidu 有且仅有五个互不相同的字符，且大小写固定。

因此先判断长度是否为 5，再检查这五个字符是否全部出现；两项都满足时，就不会有多余字符或缺少字符。

每次查询只需常数次字符检查，总处理量 O(输入总长度)，额外空间 O(1)。

#### Python

```python
def solveTechGuide():
    def solve():
        s = input()
        if len(s) != 5:
            print("No")
            return

        t = "Baidu"
        S = set(s)
        for ch in t:
            if ch not in S:
                print("No")
                return

        print("Yes")

    T = int(input())
    for _ in range(T):
        solve()

if __name__ == "__main__":
    solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(args); }
    static Scanner sc = new Scanner(System.in);

    public static void solveTechGuide(String[] args) {
        int T = sc.nextInt();
        while (T-- > 0) {
            solve();
        }
    }

    public static void solve() {
        String s = sc.next();
        if (s.length() != 5) {
            System.out.println("No");
            return;
        }

        String t = "Baidu";
        Set<Character> set = new HashSet<>();
        for (char c : s.toCharArray()) {
            set.add(c);
        }

        for (char c : t.toCharArray()) {
            if (!set.contains(c)) {
                System.out.println("No");
                return;
            }
        }
        System.out.println("Yes");
    }
}
```
