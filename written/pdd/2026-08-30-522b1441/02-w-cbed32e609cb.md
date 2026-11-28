# 分拣站缓冲道装车

## 题目

#### 题目描述

有 `n` 个包裹依次到达，第 `i` 个到达的包裹目的地编号为 `a_i`。序列 `a` 是 `1,2,…,n` 的一个排列。所有包裹必须按编号 `1,2,…,n` 的顺序装车。

缓冲道是一个栈。每次可以：

- `I`（In）：把下一个到达的包裹压入缓冲道；
- `O`（Out）：把缓冲道栈顶包裹弹出并装车。

判断能否得到要求的装车顺序。若能，输出操作序列；否则输出 `N`。合法操作串恰有 `n` 个 `I` 和 `n` 个 `O`。题面说明可行时操作序列唯一。

#### 输入描述

第一行输入正整数 `n`。

第二行输入 `n` 个正整数 `a_1,a_2,…,a_n`，保证它们是 `1` 到 `n` 的排列。

#### 输出描述

若存在合法方案，输出由 `I`、`O` 组成的操作串；否则输出 `N`。

#### 可恢复约束

- `n` 为正整数。
- `a` 是 `1,2,…,n` 的排列。
- 合法操作串长度为 `2n`。
- 原页面中 `n` 的数值上界未能可靠恢复，不补写猜测值。

#### 样例

输入

```
3
2 1 3
```

输出

```
IIOOIO
```

## 题解

### 思路
用栈保存缓冲道里的包裹，need表示下一个应装车的编号，初始为1。每个包裹到达后压栈并记I，再把所有等于need的栈顶连续弹出、记O并推进need。

当前需要的包裹已经在栈顶时，先装车即可；再压入更大编号只会把它挡住。遍历结束栈为空，就得到按1到n装车的操作串；仍有残留说明无法完成。

### 代码
```python
import sys

def mainTechGuide():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    arrival = data[1:1 + n]

    stack = []
    operations = []
    need = 1

    for package in arrival:
        stack.append(package)
        operations.append("I")
        while stack and stack[-1] == need:
            stack.pop()
            operations.append("O")
            need += 1

    print("N" if stack else "".join(operations))

if __name__ == "__main__":
    mainTechGuide()
```

### 复杂度
- 时间复杂度：`O(n)`，每个包裹恰好入栈一次、至多出栈一次。
- 空间复杂度：`O(n)`，包括栈与输出串。
