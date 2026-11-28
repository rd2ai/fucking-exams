# 树路径红蓝差的权重和

## 题目

#### 题目描述
给你一棵树，树上每个节点要么是红色要么是蓝色，根节点为1。每个节点的权重值为根节点到该节点路径上红色节点个数和蓝色节点个数的差的绝对值。求所有节点权重值之和。

##### 输入
第一行输入n个节点 第二行为每个节点的颜色 接下来n-1行为a b节点之间有一条线
>5
RBBRB
1 5
2 5
1 3
5 4

##### 输出
3

## 题解

### 思路
从根到节点的路径里，红色记+1、蓝色记-1，路径两种颜色数量差的绝对值就是当前累计值的绝对值。

遍历孩子时继承父亲累计值，再加上孩子自身颜色贡献，计入答案即可。注意包括根和当前节点本身，不是只统计孩子子树。

用迭代遍历代替深递归。每个节点处理一次，时间、空间复杂度 O(n)，权重总和使用64位整数。

#### C++

```cpp
#include <iostream>
#include <vector>
#include <string>
#include <cstdlib>
using namespace std;
void solveTechGuide(){int n;string colors;cin>>n>>colors;vector<vector<int>> graph(n);for(int i=1;i<n;i++){int u,v;cin>>u>>v;--u;--v;graph[u].push_back(v);graph[v].push_back(u);}vector<int> parent(n,-1),balance(n),order{0};parent[0]=0;balance[0]=colors[0]=='R'?1:-1;long long answer=0;for(size_t i=0;i<order.size();i++){int u=order[i];answer+=llabs(balance[u]);for(int v:graph[u])if(v!=parent[u]){parent[v]=u;balance[v]=balance[u]+(colors[v]=='R'?1:-1);order.push_back(v);}}cout<<answer<<'\n';}
int main(){solveTechGuide();}
```
