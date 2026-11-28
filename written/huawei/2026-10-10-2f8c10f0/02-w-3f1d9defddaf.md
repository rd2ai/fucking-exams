# 分组查询注意力

## 题目

#### 题目描述

实现 GQA：给定序列长度 $n$、Query 头数 $h_q$、KV 头数 $h_{kv}$、单个 Q/K 头维度 $d_k$ 和单个 V 头维度 $d_v$。保证 $h_q$ 是 $h_{kv}$ 的整数倍，令 $g=h_q/h_{kv}$，Query 头 $h$ 共享 KV 头 $\lfloor h/g\rfloor$。

每个头取矩阵中的连续列块。对单头计算缩放分数 $S=QK^T/\sqrt{d_k}$，掩码为 `1` 的位置将分数覆盖为 $-10^{30}$，掩码为 `0` 的位置保留。逐行减去最大分数，再计算 softmax 权重，与对应的 V 头加权求和。最后按 Query 头编号拼接输出。

输入格式：第一行 $n,h_q,h_{kv},d_k,d_v$，满足 $1\le n\le100$、$1\le h_q\le16$、$1\le h_{kv}\le8$、$1\le d_k,d_v\le10$。然后依次输入：

- $n$ 行 Q，每行 $h_qd_k$ 个浮点数。
- $n$ 行 K，每行 $h_{kv}d_k$ 个浮点数。
- $n$ 行 V，每行 $h_{kv}d_v$ 个浮点数。
- $n$ 行掩码，每行 $n$ 个 0 或 1。

Q、K、V 的数值范围为 $[-10,10]$。

输出格式：输出 $n$ 行，每行 $h_qd_v$ 个数，保留两位小数。

掩码边界：这里采用题目允许的有限替代值 $-10^{30}$。若某行全部被屏蔽，所有替代分数相等，softmax 会得到均匀权重；这与使用真正的负无穷时可能出现未定义值不同，不应自行把全屏蔽行改为零向量。

#### 样例 1

输入

```
2 4 2 2 2
1.0 2.0 3.0 4.0 5.0 6.0 7.0 8.0
9.0 10.0 11.0 12.0 13.0 14.0 15.0 16.0
1.0 2.0 3.0 4.0
5.0 6.0 7.0 8.0
1.0 2.0 3.0 4.0
5.0 6.0 7.0 8.0
0 0
0 0
```

输出

```
5.00 6.00 5.00 6.00 7.00 8.00 7.00 8.00
5.00 6.00 5.00 6.00 7.00 8.00 7.00 8.00
```

#### 样例 2

输入

```
2 2 1 1 1
1.0 2.0
3.0 4.0
5.0
6.0
7.0
8.0
0 1
0 0
```

输出

```
7.00 7.00
7.95 7.98
```

#### 样例 3

输入

```
2 1 1 2 1
1.0 2.0
3.0 4.0
1.0 0.0
0.0 1.0
5.0
10.0
0 0
0 0
```

输出

```
8.35
8.35
```

## 题解

### 思路

#### 先弄清哪几个Query头共享同一组KV

设分组大小g=hq/hkv，Query头h使用KV头`h//g`。例如4个Query头、2个KV头，0、1共享第0组，2、3共享第1组；按矩阵连续列块取数据。

#### 每个Query位置走完缩放、掩码、归一化、加权

先算当前Q与所有K的点积，除以sqrt(dk)。按题意用-10^30覆盖被掩码位置，再逐行减最大值、取指数并归一化，得到权重；对对应V求加权和，写进输出的当前头列块。

一次只保留当前行分数与权重，无需保存完整注意力分数矩阵。掩码方向、连续头分组与拼接顺序都保持题面规则；一行全被掩码时也沿用给定的有限负数和Softmax定义。

### 代码

```python
import sys
import math

def grouped_attention(query, key, value, mask, hq, hkv, dk, dv):
    n = len(query)
    group = hq // hkv
    output = [[0.0] * (hq * dv) for _ in range(n)]
    scale = math.sqrt(dk)
    for head in range(hq):
        shared = head // group
        q_start, k_start, v_start = head * dk, shared * dk, shared * dv
        for i in range(n):
            scores = []
            for j in range(n):
                score = sum(query[i][q_start + t] * key[j][k_start + t]
                            for t in range(dk)) / scale
                scores.append(-1e30 if mask[i][j] else score)
            maximum = max(scores)
            weights = [math.exp(score - maximum) for score in scores]
            total = sum(weights)
            for t in range(dv):
                output[i][head * dv + t] = sum(
                    weights[j] * value[j][v_start + t] for j in range(n)
                ) / total
    return output

def solveTechGuide():
    input = sys.stdin.readline
    n, hq, hkv, dk, dv = map(int, input().split())
    query = [list(map(float, input().split())) for _ in range(n)]
    key = [list(map(float, input().split())) for _ in range(n)]
    value = [list(map(float, input().split())) for _ in range(n)]
    mask = [list(map(int, input().split())) for _ in range(n)]
    output = grouped_attention(query, key, value, mask, hq, hkv, dk, dv)
    for row in output:
        print(" ".join(f"{x:.2f}" for x in row))

if __name__ == "__main__":
    solveTechGuide()
```

### 复杂度

时间复杂度：$O(h_qn^2(d_k+d_v))$，每个头计算所有 Query/Key 点积及 V 加权和。

空间复杂度：$O(n^2+nh_q(d_k+d_v)+nh_{kv}(d_k+d_v))$，包括掩码、输入及输出；单行临时缓冲仅为 $O(n)$。
