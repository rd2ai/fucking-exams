# 公约数区间和

## 题目

#### 题目描述

给定四个整数 `a,b,l,r`，定义

> `f(i)=gcd(a+i,b+i),`

其中 `gcd` 表示最大公约数。计算

> `Σ_(i=l)^rgcd(a+i,b+i)`

并将答案对 `10^9+7` 取模后输出。

#### 输入描述

每个测试文件包含多组测试数据。

第一行输入整数 `T`，满足 `1≤ T≤100`，表示测试数据组数。

接下来 `T` 行，每行输入四个整数 `a,b,l,r`，满足：

> `1≤ a,b≤10^5, 0≤ l≤ r≤10^18.`

#### 输出描述

对每组测试数据输出一行一个整数，表示上述区间和对 `10^9+7` 取模后的结果。

#### 样例 1

输入

```
4
10 12 0 3
4 9 1 3
1 7 1 3
6 20 5 8
```

输出

```
6
7
7
18
```

样例解释：四组分别为

- `gcd(10,12)+gcd(11,13)+gcd(12,14)+gcd(13,15)=2+1+2+1=6`；
- `gcd(5,10)+gcd(6,11)+gcd(7,12)=5+1+1=7`；
- `gcd(2,8)+gcd(3,9)+gcd(4,10)=2+3+2=7`；
- `gcd(11,25)+gcd(12,26)+gcd(13,27)+gcd(14,28)=1+2+1+14=18`。

#### 样例 2

输入

```
2
7 7 3 5
100000 1 0 1000000000000000000
```

输出

```
33
602733043
```

样例解释：第一组中 `a=b`，三项为 10、11、12，和为 33。第二组共有 `10^18+1` 项，不能逐项枚举。

## 题解

### 思路
令 D=|b-a|，每一项最大公约数就只剩 gcd(a+i,D)。D固定后，可以用恒等式 gcd(x,D)=Σφ(d)，求和范围是同时整除x和D的d。

交换求和顺序：对D的每个约数d，只要数一数区间[a+l,a+r]里有多少个d的倍数，再乘φ(d)即可。倍数数量用两个整除前缀相减求出，欧拉函数预处理后直接查表。a=b时单独处理，此时每项就是a+i，直接求等差数列的和。

### 代码
```python
import sys

input = sys.stdin.readline

MOD = 1_000_000_007
MAX_VALUE = 100_000
INV_TWO = (MOD + 1) // 2

def build_totients(limit):
    phi = list(range(limit + 1))
    for prime in range(2, limit + 1):
        if phi[prime] == prime:
            for multiple in range(prime, limit + 1, prime):
                phi[multiple] = phi[multiple] // prime * (prime - 1)
    return phi

def gcd_range_sum(phi, difference, left, right):
    answer = 0
    divisor = 1
    while divisor * divisor <= difference:
        if difference % divisor == 0:
            count = right // divisor - (left - 1) // divisor
            answer = (answer + phi[divisor] * (count % MOD)) % MOD

            paired = difference // divisor
            if paired != divisor:
                count = right // paired - (left - 1) // paired
                answer = (answer + phi[paired] * (count % MOD)) % MOD
        divisor += 1
    return answer

def solveTechGuide():
    phi = build_totients(MAX_VALUE)
    test_cases = int(input())
    answers = []

    for _ in range(test_cases):
        a, b, left_index, right_index = map(int, input().split())

        if a == b:
            count = (right_index - left_index + 1) % MOD
            endpoints = ((a + left_index) % MOD + (a + right_index) % MOD) % MOD
            answer = count * endpoints % MOD * INV_TWO % MOD
        else:
            difference = abs(b - a)
            left_value = a + left_index
            right_value = a + right_index
            answer = gcd_range_sum(phi, difference, left_value, right_value)

        answers.append(str(answer))

    print("\n".join(answers))

if __name__ == "__main__":
    solveTechGuide()
```

### 复杂度
设 `A=10^5`。

时间复杂度：预处理欧拉函数表需要 `O(Aloglog A)`；每组询问需要 `O(√(| b-a|))`，当 `a=b` 时为 `O(1)`。因此总时间复杂度为 `O(Aloglog A+T√(A))`。

空间复杂度：`O(A)`，用于存储欧拉函数表。
