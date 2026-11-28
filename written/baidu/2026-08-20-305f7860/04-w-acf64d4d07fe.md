# 连通图边权和最大化

## 题目

### 题目描述
给定n个节点及整数权值a[i]，可以为每个节点任意指定一个整数b[i]。对于两个不同节点：
- b[i]与b[j]不同，就连一条边，边权为min(a[i],a[j])；
- b[i]与b[j]相同，不连边。
要求最终图连通，求所有边权之和的最大值。权值允许为负数；n=1时，图视为连通，答案为0。来源未保留完整规模上界。

### 输入描述
第一行输入测试组数T。每组先输入正整数n，再输入n个整数a[i]。

### 输出描述
每组输出最大边权和。

### 整理样例
输入：
```
3
2
5 3
3
5 3 1
3
-3 -4 -5
```
输出：
```
3
5
-9
```
第二组让三个节点各自成组，边权为3、1、1。第三组让权值-3的节点单独成组，另外两个节点同组，边权和为-4-5=-9。

## 题解

### 思路
把相同b值看成一组，组内没有边、组间全部有边。若权值非负，尽量保留所有边即可；有负权时，把小权值放进同组可以去掉一批负贡献。通过交换分组，可以把最优方案整理成：排序后的一个较小权值前缀同组，其余点各自成组。

设前j项之和为P[j]。这一组与后面n-j个点连接，较小端点都在前缀里，总贡献为(n-j)×P[j]；后面各点之间仍是完全图，贡献为Σa[i]×(n-1-i)。预处理这部分后缀和，枚举j从1到n-1取最大值即可。保留至少两个组保证连通，单节点直接返回0。

### 代码
```python
import sys

def solveTechGuide():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    tests = next(data)
    answers = []
    for _ in range(tests):
        n = next(data)
        a = sorted(next(data) for _ in range(n))
        if n <= 1:
            answers.append('0')
            continue

        # 完全图中每个较小端点的贡献。
        suffix = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suffix[i] = suffix[i + 1] + a[i] * (n - 1 - i)

        prefix = 0
        best = None
        for size in range(1, n):
            prefix += a[size - 1]
            # 最小的 size 个点同组，其余各自成组。
            value = prefix * (n - size) + suffix[size]
            if best is None or value > best:
                best = value
        answers.append(str(best))
    sys.stdout.write('\n'.join(answers))

if __name__ == '__main__':
    solveTechGuide()
```

### 复杂度
排序耗时 O(n log n)，前后缀和与枚举耗时 O(n)，额外空间 O(n)。
