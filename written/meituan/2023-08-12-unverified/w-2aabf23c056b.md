# 字符串转换为矩阵

## 题目

### 题目描述
小美拿到了一个长度为n的字符串，她希望将字符串从左到右平铺成一个矩阵（先平铺第一行，然后是第二行，以此类推，矩阵有x行y列，必须保证x*y=n，即每y个字符换行，共x行）。

该矩阵的权值定义为这个矩阵的连通块数量。小美希望最终矩阵的权值尽可能小，你能帮小美求出这个最小权值吗？

注：我们定义，上下左右四个方向相邻的相同字符是连通的。

### 输入描述
第一行输入一个正整数n，代表字符串的长度。

第二行输入一个长度为n的、仅由小写字母组成的字符串。

1<=n<=10^4
### 输出描述
输出一个整数表示最小权值。
### 样例
#### 输入

```
9
aababbabb
```

#### 输出

```text
2
```

## 题解

### 思路
矩阵列数必须整除n，枚举所有合法列数即可。固定列数y后，原字符串下标i的行列为(i/y,i%y)，行优先平铺方式已经唯一确定，不允许重排字符。

用迭代洪水填充统计四向同字符连通块：每遇到未访问位置就增加一个块，从它出发标记所有可达的同色位置。相邻行尾与下一行行首并不左右相邻，必须检查列边界。

每种形状扫描O(n)，设n的约数个数为d(n)，总时间O(n×d(n))，空间O(n)。两个方向的形状都要考虑，因为它们对应的填充布局不同。

样例的3×3布局为aab/abb/abb，a、b各连成一块，共2块；出现了两种字母，答案不可能是1。

#### Python

```python
import sys
def countTechGuide(s,cols):
    n=len(s);rows=n//cols;seen=bytearray(n);count=0
    for start in range(n):
        if seen[start]:continue
        count+=1;seen[start]=1;stack=[start]
        while stack:
            u=stack.pop();r,c=divmod(u,cols)
            for v in (u-cols if r else -1,u+cols if r+1<rows else -1,u-1 if c else -1,u+1 if c+1<cols else -1):
                if v>=0 and not seen[v] and s[v]==s[u]:seen[v]=1;stack.append(v)
    return count
def solveTechGuide():
    tokens=sys.stdin.buffer.read().split();n=int(tokens[0]);s=tokens[1].decode();best=n
    for cols in range(1,n+1):
        if n%cols==0:best=min(best,countTechGuide(s,cols))
    print(best)
if __name__=='__main__':solveTechGuide()
```

#### C++

```cpp
#include <bits/stdc++.h>
using namespace std;
int countTechGuide(const string&s,int cols){int n=s.size(),rows=n/cols,count=0;vector<char>seen(n);vector<int>stack;for(int start=0;start<n;start++){if(seen[start])continue;count++;seen[start]=true;stack.push_back(start);while(!stack.empty()){int u=stack.back();stack.pop_back();int r=u/cols,c=u%cols;int neighbors[]={r?u-cols:-1,r+1<rows?u+cols:-1,c?u-1:-1,c+1<cols?u+1:-1};for(int v:neighbors)if(v>=0&&!seen[v]&&s[v]==s[u]){seen[v]=true;stack.push_back(v);}}}return count;}
int main(){int n;string s;cin>>n>>s;int best=n;for(int cols=1;cols<=n;cols++)if(n%cols==0)best=min(best,countTechGuide(s,cols));cout<<best<<"\n";}
```
