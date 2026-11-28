# 快递柜最优装载方案

## 题目

### 题目描述
小华要往一个快递柜里装包裹。快递柜总容量为 capacity，每个包裹有一个正整数体积。每个包裹只能完整装入一次，不能拆开，所选包裹总体积不能超过容量。
先让装进去的包裹数量尽可能多；如果数量相同，再选择占用空间更大的方案。

### 输入描述
第一行输入正整数 capacity，1 ≤ capacity ≤ 10000。
第二行输入 n 个正整数，表示各包裹体积，1 ≤ n ≤ 1000。n 由第二行的数字个数确定，不单独输入。原图未给单个包裹体积上限。

### 输出描述
返回三个整数组成的数组：[装载数量, 已用空间, 剩余容量]。以下独立运行代码按原图样例样式输出方括号，三个数字用空格分隔。

### 样例
输入：
```text
100
20 20 50 40 5
```
输出：
```text
[4 95 5]
```
选择体积为 20、20、50、5 的四个包裹，总体积 95，剩余容量 5。五个包裹总体积 135，无法全部装下。

## 题解

### 思路
这题有两个要求，先比数量，再比体积。比如样例按体积从小到大装，能装下 5、20、20、40，共四个，占用 85；换成 5、20、20、50，仍然是四个，占用却能提高到 95。

所以只优先装小包裹，只完成了前半个要求。容量上限是 10000，可以用一维背包，把每一种可达到的总空间都算出来。

#### 每个空间，记下最多能装几个
用 dp[s] 表示“恰好占用 s 空间，最多可以装几个包裹”。初始 dp[0] = 0，其他位置设为 -1，表示暂时凑不出来。

遇到一个体积为 v 的包裹，如果 s-v 原来能凑出来，再装这个包裹就能达到 s，包裹数量加一。将这个数量与 dp[s] 比较，留下较大的那个。

#### 为什么空间要从大往小遍历
每个包裹只有一个。倒着更新时，用到的 s-v 还保留着处理当前包裹之前的结果，当前包裹在这一轮只会算一次。如果正着更新，刚放进去的包裹可能继续被拿来凑后面的空间，相当于同一件被反复使用。

#### 最后按两个条件挑答案
遍历 0 到 capacity 的所有空间，先选 dp[s] 最大的；数量相等时选 s 更大的。这样就同时满足题目的两个要求。剩余容量用 capacity-s 计算。

体积大于柜子容量的包裹直接跳过。所有包裹都装不下时，答案是 [0 0 capacity]。

#### 为什么每个空间只保留最多数量

两个方案占用空间同为s，装得更多的方案对后续包裹永远更有利：剩余容量相同，而数量已经领先。所以dp[s]只记最大数量即可。最后跨不同s比较时，再先比数量、后比已用空间，两个目标就分清了。

### Java代码

```java
import java.io.*;
import java.util.*;

public class Main {
    static int[] solveTechGuide(int capacity, int[] packages) {
        // dp[s]：恰好占用 s 空间时，最多能装多少个包裹。
        int[] dp = new int[capacity + 1];
        Arrays.fill(dp, -1);
        dp[0] = 0;

        for (int volume : packages) {
            if (volume > capacity) continue;
            for (int s = capacity; s >= volume; s--) {
                if (dp[s - volume] >= 0) {
                    dp[s] = Math.max(dp[s], dp[s - volume] + 1);
                }
            }
        }

        int count = 0, used = 0;
        for (int s = 0; s <= capacity; s++) {
            if (dp[s] > count || (dp[s] == count && s > used)) {
                count = dp[s];
                used = s;
            }
        }
        return new int[]{count, used, capacity - used};
    }

    public static void main(String[] args) throws IOException {
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        int capacity = Integer.parseInt(in.readLine().trim());
        StringTokenizer tokens = new StringTokenizer(in.readLine());
        int[] packages = new int[tokens.countTokens()];
        for (int i = 0; i < packages.length; i++) {
            packages[i] = Integer.parseInt(tokens.nextToken());
        }
        int[] answer = solveTechGuide(capacity, packages);
        System.out.println("[" + answer[0] + " " + answer[1] + " " + answer[2] + "]");
    }
}
```

### Python代码

```python
import sys

def solveTechGuide():
    capacity = int(sys.stdin.readline())
    volumes = list(map(int, sys.stdin.readline().split()))
    dp = [-1] * (capacity + 1)
    dp[0] = 0
    for volume in volumes:
        for used in range(capacity, volume - 1, -1):
            if dp[used - volume] >= 0:
                dp[used] = max(dp[used], dp[used - volume] + 1)
    count, used = max((count, used) for used, count in enumerate(dp))
    print(f'[{count} {used} {capacity - used}]')

if __name__ == '__main__':
    solveTechGuide()
```

### 复杂度

时间复杂度 O(n × capacity)，额外空间 O(capacity)。按题面上限，最多约一千万次状态检查。
