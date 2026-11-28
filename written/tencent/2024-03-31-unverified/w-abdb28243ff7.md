# 字符矩阵中的tencent路径

## 题目

### 题目描述
小腾拿到了一个字符矩阵，她可以从任意一个地方出发，希望走 6 步后恰好形成tencent字符串。小腾想知道，共有多少种不同的行走方案？

注：每一步可以选择上、下、左、右中任意一个方向进行行走。不可行走到矩阵外部。

允许重复经过同一格，不同起点或移动序列视为不同方案。输入第一行n、m，随后n行各含m个小写字母。1≤n,m≤100；输出方案数，不取模。

## 题解

### 思路
从每个字符为t的位置出发，按tencent的顺序搜索。当前格必须匹配当前字符，随后尝试上下左右的下一格；匹配到最后一个t，就找到一条方案。

起点已经贡献一个字符，因此7个字符对应6次移动。这里只限制路径上的字符顺序，允许重复经过同一格，不使用visited数组；不同起点或移动序列分别计数。

目标长度固定为7，搜索深度最多7。时间上界O(nm×4⁶)，递归额外空间O(7)，矩阵空间O(nm)。C++计数使用64位。

#### Python

```python
def solveTechGuide():
    result = 0
    target = "tencent"
    moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    def dfsTechGuide(matrix, x, y, idx):
        nonlocal result
        # 边界条件判断
        if idx == 6:
            if target[idx] == matrix[x][y]:
                result += 1
            return
        # 如果当前位置的字符与目标字符不相等，则返回
        if target[idx] != matrix[x][y]:
            return
        # 继续搜索上、下、左、右四个方向
        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            # 判断是否越界
            if 0 <= nx < len(matrix) and 0 <= ny < len(matrix[0]):
                dfsTechGuide(matrix, nx, ny, idx + 1)

    # 输入字符矩阵的行数和列数
    n, m = map(int, input().split())
    matrix = []

    for _ in range(n):
        matrix.append(list(input()))

    # 遍历字符矩阵的每一个位置，从任意起点开始进行dfs
    for i in range(n):
        for j in range(m):
            dfsTechGuide(matrix, i, j, 0)

    print(result)
if __name__ == "__main__":
    solveTechGuide()
```

#### C++

```cpp
#include <iostream>
#include <vector>

using namespace std;

long long result = 0;
string target = "tencent";
vector<vector<int>> moves = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

void dfsTechGuide(vector<vector<char>>& matrix, int x, int y, int idx) {
    // 边界条件判断
    if (idx == 6) {
        if (target[idx] == matrix[x][y]) {
            result++;
        }
        return;
    }
    // 如果当前位置的字符与目标字符不相等，则返回
    if (target[idx] != matrix[x][y]) {
        return;
    }
    // 继续搜索上、下、左、右四个方向
    for (auto& move : moves) {
        int nx = x + move[0];
        int ny = y + move[1];
        // 判断是否越界
        if (nx >= 0 && nx < matrix.size() && ny >= 0 && ny < matrix[0].size()) {
            dfsTechGuide(matrix, nx, ny, idx + 1);
        }
    }
}

int solveTechGuide() {
    int n, m;
    cin >> n >> m;
    vector<vector<char>> matrix(n, vector<char>(m));
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < m; ++j) {
            cin >> matrix[i][j];
        }
    }
    // 遍历字符矩阵的每一个位置，从任意起点开始进行dfs
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < m; ++j) {
            dfsTechGuide(matrix, i, j, 0);
        }
    }
    cout << result << endl;
    return 0;
}
int main(){return solveTechGuide();}
```
