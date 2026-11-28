# 恰好包含 k 种字母的子序列

## 题目

### 题目描述
在数学中，某个序列的子序列是从最初序列通过去除某些元素但不破坏余下元素的相对位置而形成的新序列，如对于字符串"abc"，"ab" 和 "ac” 都是其子序列，而"cb"和"ca"不是。

小度有一个长度为n的仅由小写字母组成的字符串s，小度想知道 s有多少子序列恰好包含k种字母?

输入描述
第一行输入两个正整数n和k。
第二行输入一个长度为n的仅包含小写字母的字符串s。(1≤n<10^5,1<k≤26)

```bash
6 5
eecbad
```
输出描述
由于答案可能会很大，因此你只需要输出子序列个数对10^9+7取模的结果即可。

```bash
3
```

解释
显然有两个子序列"ecbad"满足要求，同时s自己也满足要求，因此答案为3

相同字符选取位置不同，作为不同子序列计数。

## 题解

### 思路
先按字母统计出现次数c。若选用这个字母，可以从它的c个位置中选任意非空子集，共2^c-1种选法；不选则只有1种。

设dp[j]为处理过若干种字母后，恰好选了j种的方案数。处理当前字母时，倒序更新dp[j]+=dp[j-1]×(2^c-1)。倒序可防止同一种字母被重复选用。

每组位置的选择都唯一确定一个子序列，因此不必额外排列字符。时间复杂度 O(n+26k+26 log n)，空间复杂度 O(k+26)，不计输入字符串。

#### C++

```cpp
#include <bits/stdc++.h>
using namespace std;

const int N = 1e5 + 5;
long long dp[27];
const long long mod = 1e9 + 7;
char s[N];
long long qpow(long long a, long long b)
{
    long long res = 1;
    while (b)
    {
        if (b & 1)
        {
            res = res * a % mod;
        }
        b /= 2;
        a = a * a % mod;
    }
    return res;
}
int v[30],w[30];
int solveTechGuide()
{
    int n, k;
    scanf("%d%d", &n, &k);
    scanf("%s", s + 1);
    map<char, int> mp;
    for (int i = 1; i <= n; i++)
        mp[s[i]]++;
    for (char i = 'a'; i <= 'z'; i++)
    {
        v[i - 'a'] = qpow(2, mp[i]) - 1;
        w[i - 'a'] = 1;
    }
    dp[0] = 1;
    for (int i = 0; i < 26; i++)
    {
        for (int j = k; j >= 1; j--)
        {
            if (j >= w[i])
            {
                dp[j] = (dp[j] + dp[j - w[i]] * v[i]) % mod;
            }
        }
    }

    cout << dp[k] << endl;
    return 0;
}
int main(){return solveTechGuide();}
```
