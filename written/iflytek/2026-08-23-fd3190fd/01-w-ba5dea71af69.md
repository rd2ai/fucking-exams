# 骰子好运的期望轮数

## 题目

#### 题目描述

有一个 $n$ 面骰子，每个面写有一个数字，且各个面朝上的概率相同。

每轮独立抛两次骰子。只有第一次朝上的数字为 $a$，并且第二次朝上的数字为 $b$，这一轮才算得到好运。不断进行游戏，直到第一次得到好运时停止，求所需轮数的期望。

#### 输入描述

第一行输入三个整数 $n,a,b$，分别表示骰子面数和两个目标数字。

第二行输入 $n$ 个非负整数 $x_1,x_2,\ldots,x_n$，表示各个面上的数字。

题目保证 $a\ne b$，并且 $a,b$ 都至少出现一次。

#### 输出描述

输出期望轮数，保留一位小数。

#### 样例 1

输入

```
3 8 5
8 5 5
```

输出

```
4.5
```

解释

数字 $8$ 出现在 $1$ 个面，数字 $5$ 出现在 $2$ 个面。一轮成功的概率为

$$
\frac{1}{3}\times\frac{2}{3}=\frac{2}{9},
$$

因此期望轮数为 $9/2=4.5$。

#### 样例 2

输入

```
4 0 1
0 0 1 1
```

输出

```
4.0
```

## 题解

### 思路
第一次抛出 a 的概率是 count[a]/n，第二次抛出 b 的概率是 count[b]/n。两次独立，一轮同时满足条件的概率就是它们的乘积 p。

各轮失败后都回到相同起点，因此期望满足 E=1+(1-p)E，解出来就是 E=1/p。扫一遍骰面统计次数，再代入 n²/(count[a]×count[b])，按要求输出精度。

### 代码
```python
import sys

def solveTechGuide():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, a, b = data[:3]
    faces = data[3:3 + n]

    count_a = sum(value == a for value in faces)
    count_b = sum(value == b for value in faces)

    expectation = n * n / (count_a * count_b)
    print(f"{expectation:.1f}")

if __name__ == "__main__":
    solveTechGuide()
```

### 复杂度
时间复杂度：$O(n)$。

空间复杂度：$O(n)$（按当前代码一次读入全部输入）；若逐个读取并计数，可降为 $O(1)$ 额外空间。
