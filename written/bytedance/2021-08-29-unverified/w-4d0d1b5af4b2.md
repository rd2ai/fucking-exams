# 最早学习技能的天数

## 题目

### 整理题意
角色初始三个属性均为0，连续n天，每天结束时三个属性分别增加给定的非负数。m个技能分别要求三个属性达到给定的正整数门槛。

对每个技能，求最早在哪一天结束时满足全部门槛；直到第n天仍不满足输出-1。技能查询互相独立，不消耗属性。

### 输入描述
先输入n、m，再输入n行三个每日增量，之后m行三个技能门槛。

### 输出描述
每个技能输出一行最早天数。

## 题解

### 思路
先对三种每日增量分别求前缀和，得到任意一天结束时的累计属性。

每天增长非负，所以“全部属性达到门槛”具有单调性：某天满足，之后都满足。对每个技能二分最早满足的天数，每次只比较三个前缀和值。

不能按三种属性分别找到一天后直接相加，要求的是同一天全部达到。时间复杂度O(n+m log n)，空间复杂度O(n)，累计属性使用64位整数。

#### C++

```cpp
#include <iostream>
#include <vector>
#include <array>
using namespace std;
void solveTechGuide(){int n,m;cin>>n>>m;vector<array<long long,3>> prefix(n+1);for(int i=1;i<=n;i++)for(int j=0;j<3;j++){long long value;cin>>value;prefix[i][j]=prefix[i-1][j]+value;}while(m--){array<long long,3> need;cin>>need[0]>>need[1]>>need[2];int left=1,right=n,answer=-1;while(left<=right){int mid=(left+right)/2;if(prefix[mid][0]>=need[0]&&prefix[mid][1]>=need[1]&&prefix[mid][2]>=need[2]){answer=mid;right=mid-1;}else left=mid+1;}cout<<answer<<'\n';}}
int main(){solveTechGuide();}
```
