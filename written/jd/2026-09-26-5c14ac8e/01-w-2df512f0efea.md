# DBSCAN 点类型判定

## 题目

#### 题目描述

给定 `n` 个 `d` 维样本，邻域半径 `eps` 和最小样本数 `min_samples`。不需要求聚类簇编号，只需输出每个点的类型：核心点为 `2`，边界点为 `1`，噪声点为 `0`。

点 `i` 的邻域包含所有与它的欧氏距离不超过 `eps` 的点，包含点自身。若邻域点数不少于 `min_samples`，该点是核心点；否则，如果它位于至少一个核心点的邻域内，就是边界点；剩余点为噪声点。边界点不能像核心点一样继续扩张邻域。

输入一行 JSON，字段 `X` 为样本矩阵，`eps` 为正浮点数，`min_samples` 为不小于 `1` 的整数。约束为 `1<n<20`、`0<d<10`。

输出一行长度为 `n` 的 JSON 整数数组，元素间保留空格。数值计算只允许使用 NumPy、pandas 或 scikit-learn；下面使用 NumPy，标准库负责输入输出与 JSON 解析。

#### 样例

输入

```
{"X":[[0,0],[0,0.1],[0.1,0],[5,5]],"eps":0.2,"min_samples":3}
```

输出

```
[2, 2, 2, 0]
```

## 题解

### 思路

#### 先一次性确定全部核心点

计算两两欧氏距离平方，用`距离平方≤eps²`得到邻接矩阵。对角线也为真，因此每个点把自己计入邻域。邻域数量达到min_samples就标记核心点。

剩余点只要邻近至少一个核心点，就是边界点；否则为噪声。必须先把核心集合算完，再判剩余点，避免处理顺序影响结果。

例如A是核心、B在A邻域内，B可成为边界；C只邻近B而不邻近任何核心，则仍是噪声。边界点不能继续扩张。本题只判三种类型，无需真正生成簇编号。

### 代码

实现使用NumPy，运行环境需提供该库。

```python
import sys
import json
import numpy as np

def classify_points(x, eps, min_samples):
    diff = x[:, None, :] - x[None, :, :]
    adjacent = np.sum(diff * diff, axis=2) <= eps * eps
    core = adjacent.sum(axis=1) >= min_samples
    near_core = adjacent[:, core].any(axis=1)
    types = np.zeros(len(x), dtype=int)
    types[near_core & ~core] = 1
    types[core] = 2
    return types.tolist()

def solveTechGuide():
    data = json.loads(sys.stdin.readline())
    x = np.asarray(data["X"], dtype=float)
    result = classify_points(x, float(data["eps"]), int(data["min_samples"]))
    print(json.dumps(result))

if __name__ == "__main__":
    solveTechGuide()
```

### 复杂度

时间复杂度：`O(n^2d)`，枚举所有点对并计算各维度差值，后续布尔运算不超过 `O(n^2)`。

空间复杂度：`O(n^2d)`，主要为广播得到的三维差值张量。
