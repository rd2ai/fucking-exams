# 平衡树

## 题目

### 整理题意
给定n个互不相同的整数，按输入顺序插入二叉搜索树，小于当前节点放左边，大于放右边。

若每个节点的左右子树高度差都不超过min(11,floor(n/2))，则称为平衡。空树高度为0，叶子高度为1。判断是否平衡。

### 输入描述
第一行测试组数T，每组先输入n，再输入n个互异整数。

### 输出描述
每组输出YES或NO。

## 题解

### 思路
先按定义建立BST，再求每个节点的真实子树高度。不能用“沿最左边走几步”代替左子树高度，因为最深路径可能中途转向。

插入时，新节点编号总大于父亲编号，因此按插入编号逆序处理，就能保证孩子高度先计算。当前高度为max(左高,右高)+1，同时检查高度差是否超过阈值。

简单BST插入最坏O(n²)，高度汇总O(n)，空间O(n)。适合中小规模输入；不使用递归，避免单链树栈溢出。

#### C++

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <cstdlib>
using namespace std;
void solveTechGuide(){int t;cin>>t;while(t--){int n;cin>>n;vector<long long>a(n);for(auto &v:a)cin>>v;vector<vector<int>>child(n,vector<int>(2,-1));for(int i=1;i<n;i++){int u=0;while(true){int side=a[i]>a[u];if(child[u][side]==-1){child[u][side]=i;break;}u=child[u][side];}}vector<int>h(n);bool valid=true;int limit=min(11,n/2);for(int i=n-1;i>=0;i--){int l=child[i][0]<0?0:h[child[i][0]],r=child[i][1]<0?0:h[child[i][1]];h[i]=max(l,r)+1;if(abs(l-r)>limit)valid=false;}cout<<(valid?"YES":"NO")<<'\n';}}
int main(){solveTechGuide();}
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
    static void solveTechGuide(){Scanner sc=new Scanner(System.in);int t=sc.nextInt();while(t-->0){int n=sc.nextInt();long[] a=new long[n];for(int i=0;i<n;i++)a[i]=sc.nextLong();int[][] child=new int[n][2];for(int[] c:child)Arrays.fill(c,-1);for(int i=1;i<n;i++){int u=0;while(true){int side=a[i]>a[u]?1:0;if(child[u][side]<0){child[u][side]=i;break;}u=child[u][side];}}int[] h=new int[n];boolean valid=true;int limit=Math.min(11,n/2);for(int i=n-1;i>=0;i--){int l=child[i][0]<0?0:h[child[i][0]],r=child[i][1]<0?0:h[child[i][1]];h[i]=Math.max(l,r)+1;if(Math.abs(l-r)>limit)valid=false;}System.out.println(valid?"YES":"NO");}}

}
```

#### Python

```python
import sys

def solveTechGuide():
    data=iter(map(int,sys.stdin.buffer.read().split()));t=next(data)
    for _ in range(t):
        n=next(data);a=[next(data) for _ in range(n)];child=[[-1,-1] for _ in range(n)]
        for i in range(1,n):
            u=0
            while True:
                side=int(a[i]>a[u])
                if child[u][side]<0:child[u][side]=i;break
                u=child[u][side]
        h=[0]*n;valid=True;limit=min(11,n//2)
        for i in range(n-1,-1,-1):
            l=h[child[i][0]] if child[i][0]>=0 else 0;r=h[child[i][1]] if child[i][1]>=0 else 0
            h[i]=max(l,r)+1
            if abs(l-r)>limit:valid=False
        print('YES' if valid else 'NO')
if __name__=='__main__':solveTechGuide()
```
