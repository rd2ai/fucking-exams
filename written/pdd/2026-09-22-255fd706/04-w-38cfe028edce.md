# 括号串翻转与合法查询

## 题目

#### 题目描述

给定只含 `(`、`)` 的长度 `n` 字符串，执行 `q` 个操作：

- `F l r`：将下标 `l` 到 `r` 的每个括号替换为相反括号，即左变右、右变左，字符顺序不变。
- `Q l r`：判断该子串是否为合法括号序列，是则输出 `YES`，否则输出 `NO`。

输入格式：首行 `n,q`，`1≤ n,q≤200000`；第二行字符串；后续 `q` 行操作。下标从 `1` 开始，`1≤ l≤ r≤ n`。

输出格式：每个查询输出一行，翻转不产生输出。合法示例为 `()`、`(())`、`()()`、`((()))`；`)(`、`(()`、`())(` 不合法。

#### 样例 1

输入

```
6 5
(()())
Q 1 6
F 2 5
Q 1 6
F 3 4
Q 1 6
```

输出

```
YES
YES
NO
```

## 题解

### 思路

#### 合法括号序列要同时满足两件事

左括号记+1，右括号记-1。总和为0表示数量相等，最小前缀不小于0表示任何时候都没先用掉过多右括号。

线段树节点记录总和s、最小前缀mn、最大前缀mx。合并左A右B时，总和相加，右边前缀要先加A.s，因此`mn=min(A.mn,A.s+B.mn)`，mx同理取max。

#### 翻转括号就是所有值变号

整段取负后，新状态为`(-s,-mx,-mn)`，用布尔懒标记记录，两次翻转互相抵消。查询必须按从左到右合并，最后检查s=0且mn≥0。

例如`) (`数量虽相等，首前缀为-1，仍不合法；这个条件也解释为什么只存左右括号数量不够。

### 代码

```python
import sys
input = sys.stdin.readline

class BracketTree:
    def __init__(self, text):
        self.n = len(text)
        size = 4 * self.n
        self.total = [0] * size
        self.minimum = [0] * size
        self.maximum = [0] * size
        self.lazy = [False] * size
        self.build(1, 0, self.n - 1, text)

    def pull(self, node):
        left, right = 2 * node, 2 * node + 1
        self.total[node] = self.total[left] + self.total[right]
        self.minimum[node] = min(self.minimum[left], self.total[left] + self.minimum[right])
        self.maximum[node] = max(self.maximum[left], self.total[left] + self.maximum[right])

    def build(self, node, left, right, text):
        if left == right:
            value = 1 if text[left] == '(' else -1
            self.total[node] = value
            self.minimum[node] = min(0, value)
            self.maximum[node] = max(0, value)
            return
        middle = (left + right) // 2
        self.build(node * 2, left, middle, text)
        self.build(node * 2 + 1, middle + 1, right, text)
        self.pull(node)

    def apply(self, node):
        self.total[node] = -self.total[node]
        self.minimum[node], self.maximum[node] = -self.maximum[node], -self.minimum[node]
        self.lazy[node] = not self.lazy[node]

    def push(self, node):
        if self.lazy[node]:
            self.apply(node * 2)
            self.apply(node * 2 + 1)
            self.lazy[node] = False

    def flip(self, node, left, right, ql, qr):
        if ql <= left and right <= qr:
            self.apply(node)
            return
        self.push(node)
        middle = (left + right) // 2
        if ql <= middle:
            self.flip(node * 2, left, middle, ql, qr)
        if qr > middle:
            self.flip(node * 2 + 1, middle + 1, right, ql, qr)
        self.pull(node)

    def query(self, node, left, right, ql, qr):
        if ql <= left and right <= qr:
            return self.total[node], self.minimum[node]
        self.push(node)
        middle = (left + right) // 2
        if qr <= middle:
            return self.query(node * 2, left, middle, ql, qr)
        if ql > middle:
            return self.query(node * 2 + 1, middle + 1, right, ql, qr)
        a = self.query(node * 2, left, middle, ql, qr)
        b = self.query(node * 2 + 1, middle + 1, right, ql, qr)
        return a[0] + b[0], min(a[1], a[0] + b[1])

def solveTechGuide():
    n, q = map(int, input().split())
    tree = BracketTree(input().strip())
    for _ in range(q):
        operation, raw_left, raw_right = input().split()
        left, right = int(raw_left) - 1, int(raw_right) - 1
        if operation == 'F':
            tree.flip(1, 0, n - 1, left, right)
        else:
            total, minimum = tree.query(1, 0, n - 1, left, right)
            print('YES' if total == 0 and minimum >= 0 else 'NO')

solveTechGuide()
```

### 复杂度

时间复杂度：`O(n+qlog n)`，建树为 `O(n)`，每次修改或查询为 `O(log n)`。

空间复杂度：`O(n)`，保存输入及四个线段树数组，递归深度为 `O(log n)`。
