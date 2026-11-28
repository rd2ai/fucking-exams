# 排列权值之和

## 题目

### 题目描述
小蚁定义一个数组的权值为：相邻两数乘积为奇数的对数。

例如， [4,3,1,5,2] 的权值是 2 ，因为有两对相邻的元素乘积为奇数：3*1=3 、1*5=5  。

小蚁想知道，长度为 n 的所有排列权值之和是多少？由于答案过大，请对 10^9 + 7 取模。

排列指：1 到 n 每个正整数都出现过且仅出现了 1 次。

### 输入描述
一个正整数n，1 < n < 10^6  。

```text
3
```

### 输出描述
长度为 n 的所有排列权值之和，对 10^9 + 7 取模的值。

```text
4
```
### 样例说明

长度为 3 的排列中，[1,3,2]、[3,1,2]、[2,1,3]、[2,3,1]  的权值是 1 ，其他的权值为 0 。所以总权值为 4 。

## 题解

### 思路
乘积为奇数，当且仅当两个数都为奇数。设1到n中有o=(n+1)/2个奇数。

改为计算每一对不同奇数的贡献。选出一对有C(o,2)种方法，把这两个数看作一个整体：内部有2种顺序，整体连同其余n-2个数共有n-1个对象，排列数为(n-1)!。所以答案为C(o,2)×2×(n-1)!。

同一个排列若有多个相邻奇数对，就会被贡献对应次数，恰好等于权值，不需要去重。代码将(n-1)!写成(n-1)×(n-2)!，逐步取模。时间O(n)，额外空间O(1)。

#### Python

```python
def solveTechGuide():
    n = int(input())
    mod = int(1e9 + 7)
    f = 1
    for i in range(1, n - 1):
        f = (f * i) % mod
    odd = (n + 1) // 2
    c = (odd - 1) * odd // 2
    ans = c * 2 % mod * (n - 1) % mod * f % mod
    print(ans)
if __name__ == "__main__":
    solveTechGuide()
```

#### C++

```cpp
#include <iostream>
using namespace std;

const int mod = 1e9 + 7;

int solveTechGuide() {
    int n;
    cin >> n;
    long long f = 1;
    for (int i = 1; i <= n - 2; ++i) {
        f = (f * i) % mod;
    }
    long long odd = (n + 1) / 2;
    long long c = (odd - 1) * odd / 2;
    long long ans = c * 2 % mod * (n - 1) % mod * f % mod;
    cout << ans << endl;
    return 0;
}
int main(){return solveTechGuide();}
```
