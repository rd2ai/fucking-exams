# 往仓库放货物的最大数量

## 题目

### 整理题意
地面分为n个等宽槽格，各格以非正整数h表示地下可用深度，实际深度为-h。木板宽w格、厚1格，选定连续w格作为统一的水平放置位置，允许在该位置竖直叠放。

一块板覆盖的各槽格都必须有足够深度，不要求与每格槽底接触。求某个位置最多能叠几块；w>n时输出0。

### 输入描述
先输入w、n，再输入n个非正整数深度，允许用逗号分隔。

### 整理样例
输入：
```text
2
5
0,-2,-2,-3,0
```
输出：
```text
2
```

## 题解

### 思路
固定连续w格的位置时，可放层数受最浅格限制，等于这w个实际深度的最小值。枚举所有位置，取窗口最小值的最大值。

用单调递增队列维护深度：右端加入新格前，移除队尾不更小的深度；再移除已经离开窗口的队头。窗口达到w格时，队头就是最浅深度。

每个下标最多进出队列一次，时间复杂度O(n)，空间复杂度O(n)。

#### C++

```cpp
#include <iostream>
#include <string>
#include <sstream>
#include <vector>
#include <deque>
#include <algorithm>
#include <iterator>
using namespace std;
void solveTechGuide(){string text((istreambuf_iterator<char>(cin)),istreambuf_iterator<char>());for(char &c:text)if(c==',')c=' ';stringstream ss(text);int w,n;ss>>w>>n;vector<long long> depth(n);for(auto &x:depth){ss>>x;x=-x;}deque<int> q;long long answer=0;for(int i=0;i<n;i++){while(!q.empty()&&depth[q.back()]>=depth[i])q.pop_back();q.push_back(i);while(!q.empty()&&q.front()<=i-w)q.pop_front();if(i+1>=w)answer=max(answer,depth[q.front()]);}cout<<answer<<'\n';}
int main(){solveTechGuide();}
```
