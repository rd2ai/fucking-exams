# 交换指定节点的左右孩子

## 题目

### 整理题意
给定一棵二叉树，多次选择一个节点，交换该节点的左、右孩子。所有操作结束后，输出从根开始的中序遍历。

### 整理后的输入输出接口
第一行 n、m、root，分别表示节点数、操作次数和根编号。节点编号为 1～n。
接下来 n 行，第 i 行给出节点 i 的左、右孩子编号，0 表示没有孩子。再输入 m 个节点编号，每个编号表示交换一次该节点的左右孩子。

输出一行中序遍历的节点编号，用空格分隔。

## 题解

### 思路
直接按节点编号保存 left、right 两个孩子，无需把树映射到完全二叉树的数组下标。每次操作只交换这两个孩子指针，节点编号和其他连接都不变。

最后用栈完成中序遍历：先不断沿左孩子入栈，弹出节点并输出，再进入它的右孩子。任意形状的树都适用，也不会因树很深而递归溢出。

时间复杂度 O(n+m)，空间复杂度 O(n)。

#### C++

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
void solveTechGuide(){
    int n,m,root;cin>>n>>m>>root;vector<int>left(n+1),right(n+1);
    for(int i=1;i<=n;i++)cin>>left[i]>>right[i];
    for(int i=0;i<m;i++){int u;cin>>u;swap(left[u],right[u]);}
    vector<int> stack;int u=root;bool first=true;
    while(u!=0||!stack.empty()){
        while(u!=0){stack.push_back(u);u=left[u];}
        u=stack.back();stack.pop_back();if(!first)cout<<' ';first=false;cout<<u;u=right[u];
    }
    cout<<'\n';
}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);solveTechGuide();}
```
