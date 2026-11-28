# 可旋转积木的最多层数

## 题目

### 题目描述
给定若干块矩形积木，每块给出长、宽，允许将积木旋转 90°。上层积木的两个边长分别不大于下层对应边长时，可以叠放；相等也允许。每块积木最多使用一次。

求最多能叠多少层。

### 输入描述
输入一个二维整数列表，每一对整数表示一块积木的两条边长，格式如下例。

### 输出描述
输出最大层数；没有积木时为 0。

### 示例
输入：
```text
[[5,4],[6,3],[6,7],[6,6],[4,6]]
```
输出：
```text
4
```

## 题解

### 思路
先把每块积木写成 (短边,长边)。这样不会漏掉旋转方案：两块矩形能通过旋转满足包含关系，当且仅当短边、长边分别都能比较通过。

按短边升序、长边升序排序后，只需在长边上找最长不下降子序列。短边已经不下降，长边再不下降，就能把选出的积木按相反顺序从底向上叠放。

这里相等也能叠，所以维护子序列尾部数组时，用 upper_bound 找第一个严格大于当前长边的位置替换；不能使用求严格递增序列的 lower_bound。

时间复杂度 O(n log n)，空间复杂度 O(n)。

#### C++

```cpp
#include <iostream>
#include <vector>
#include <string>
#include <sstream>
#include <algorithm>
#include <iterator>
#include <cctype>
using namespace std;
int layersTechGuide(vector<pair<long long,long long>> blocks){
    for(auto &b:blocks)if(b.first>b.second)swap(b.first,b.second);
    sort(blocks.begin(),blocks.end());vector<long long> tail;
    for(auto b:blocks){auto it=upper_bound(tail.begin(),tail.end(),b.second);if(it==tail.end())tail.push_back(b.second);else *it=b.second;}
    return static_cast<int>(tail.size());
}
int main(){
    string text((istreambuf_iterator<char>(cin)),istreambuf_iterator<char>());
    for(char &c:text)if(!isdigit(static_cast<unsigned char>(c)))c=' ';
    stringstream input(text);long long a,b;vector<pair<long long,long long>> blocks;
    while(input>>a>>b)blocks.push_back({a,b});
    cout<<layersTechGuide(blocks)<<'\n';
}
```
