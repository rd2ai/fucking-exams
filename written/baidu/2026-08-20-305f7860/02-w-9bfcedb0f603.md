# 相邻逆序交换洗牌

## 题目

#### 题目描述

给定一个长度为 $n$ 的排列 $p$，执行恰好 $k$ 次局部操作。每次从左到右找到第一个满足

$$
 p_i > p_{i+1}
$$

的位置，交换 $p_i$ 与 $p_{i+1}$。如果当前排列不存在这样的相邻逆序，则本次操作不改变排列。

输出所有操作结束后的排列。

#### 输入输出

每组数据给出 $n,k$ 和一个长度为 $n$ 的排列。输出最终排列。数据范围允许 $k$ 很大，因此不能简单执行 $k$ 轮完整扫描。

## 题解

### 思路
每次都从头找下降位置，会白白重复检查已经有序的前缀。维护一个扫描指针：遇到相邻逆序就交换一次，然后向左退一格，看看刚移过来的小数是否还需要继续前移。

交换次数达到 k，或者指针走到数组末尾，就可以结束。即使 k 很大，数组已经有序之后也无须继续做空操作。

### 代码
```python
import sys

def shuffle_times(p, k):
    n = len(p)
    i = 0
    done = 0

    while done < k:
        while i + 1 < n and p[i] <= p[i + 1]:
            i += 1
        if i + 1 >= n:
            break
        p[i], p[i + 1] = p[i + 1], p[i]
        done += 1
        if i > 0:
            i -= 1
    return p

def solveTechGuide():
    data = list(map(int, sys.stdin.buffer.read().split()))
    it = iter(data)
    t = next(it)
    ans = []
    for _ in range(t):
        n = next(it)
        k = next(it)
        p = [next(it) for _ in range(n)]
        ans.append(" ".join(map(str, shuffle_times(p, k))))
    print("\n".join(ans))

if __name__ == "__main__":
    solveTechGuide()
```

### 复杂度
若实际发生了 $s$ 次交换，扫描指针的均摊移动量为 $O(n+s)$，空间复杂度为 $O(n)$。由于 $s$ 不超过初始逆序对数量，$k$ 很大时也不会真的执行 $k$ 轮空操作。
