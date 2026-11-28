# 收藏家

## 题目

### 题目描述
小美爱上了收藏！现在他给自己修建了一排n个收藏夹分别编号为1,2,3,...,n。

有时小美会改变某一个收藏夹里的内容，例如从中拿入、拿出一些藏品，这样的操作会改变小美对这个收藏夹的欣赏程度，我们记编号为i的收藏夹小美对其的欣赏程度为ai。还有一些时候，小美会欣赏连续编号的一些收藏夹，例如编号为L,L+1,L+2,...,R-1,R的这一些收藏夹，他能从中获得的满足感为这些收藏夹的欣赏程度之和，即 Σ(i=L到R)a[i]。

小美想在欣赏之前提前做一些评估，想知道如果他选择编号区间为[L,R]的收藏夹，能给他带来的满足感是多少。小美想请你，最好的朋友，来帮帮他。
### 输入描述
第一行两个整数n和m，表示小美的收藏夹数量和小美的操作数量。初始时刻收藏夹都是空的，也即ai=0(i∈[1,n])

第二行m个整数op1,op2,...,opm。

第三行m个整数x1,x2,...,xm。

第四行m个整数y1,y2,...,ym，这些共同表示了m次操作。具体而言，对第i次操作，opi=0时表示为一次收藏夹更新操作，会将xi位置的收藏夹
欣赏程度更新为yi，即axi=yi；opi=1时表示为一次查询操作，表示如果小美欣赏编号在区间[xi,yi]的收藏夹，能获得的满足感是多少，也即区间和的值。

对于所有的数据，1≤n,m≤ 50000,opi∈{0,1},当opi=0 时,1≤xi≤n,0≤yi≤10000; 当opi=1 时，1≤xi≤yi≤n。保证至少有一次opi=1 的操作。
### 输出描述
对每个opi=1的操作，输出一个数表示对应答案。空格隔开所有答案。

### 样例
#### 输入

```text
4 7
1 0 1 0 1 0 1
1 1 1 3 1 4 1
3 2 3 5 3 100 3
```

#### 输出

```text
0 2 7 7
```
#### 样例说明
操作记录为

0 0 0 0 (初始)
<询问[1,3],结果为0+0+0>

2 0 0 0 <1号更改为2>
<询问[1,3],结果为2+0+0>

2 0 5 0 <3号更改为5>
<询问[1,3],结果为2+0+5>

2 0 5 100 <4号更改为100>
<询问[1,3],结果为2+0+5>

## 题解

### 思路
维护单点赋值与区间求和，适合用树状数组。树状数组每个位置保存一段长度为lowbit(i)的区间和，查询前缀时不断减去lowbit，单点增加时不断加上lowbit，不需要显式父子指针。

赋值a[x]=y不能直接执行add(x,y)，要先取得旧值old，再增加差值y-old。区间[L,R]的和等于prefix(R)-prefix(L-1)。初始数组全为0。

输入不是m行三元组，而是先给出整组op，再给整组x、整组y，必须分别读取。每次更新和查询O(log n)，总时间O(n+m log n)，空间O(n+m)，包含操作数组。

#### Java

```java
import java.util.*;

class BinTree {
    private int[] l;
    private int n;

    public BinTree(int n) {
        l = new int[n + 1];
        this.n = n;
    }

    private int lowbit(int x) {
        return x & -x;
    }

    public void add(int x, int y) {
        while (x <= n) {
            l[x] += y;
            x += lowbit(x);
        }
    }

    public int cal(int x) {
        int ans = 0;
        while (x > 0) {
            ans += l[x];
            x -= lowbit(x);
        }
        return ans;
    }
}

public class Main {
 public static void main(String[] args){solveTechGuide(args);}
    public static void solveTechGuide(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int m = sc.nextInt();
        int[] op = new int[m];
        int[] x = new int[m];
        int[] y = new int[m];
        for (int i=0;i<m;i++) op[i]=sc.nextInt();
        for (int i=0;i<m;i++) x[i]=sc.nextInt();
        for (int i=0;i<m;i++) y[i]=sc.nextInt();

        BinTree tree = new BinTree(n);
        List<Integer> ans = new ArrayList<>();
        for (int i = 0; i < m; i++) {
            if (op[i] == 1) {
                ans.add(tree.cal(y[i]) - tree.cal(x[i]-1));
            } else {
                int cur = tree.cal(x[i]) - tree.cal(x[i]-1);
                tree.add(x[i], y[i] - cur);
            }
        }
        System.out.println(ans.toString().replaceAll("[\\[\\],]",""));
    }
}
```

#### C++

```cpp
#include <iostream>
#include <vector>

using namespace std;

class BinaryIndexedTree {
public:
    BinaryIndexedTree(int n) : l(n + 1), n(n) {}

    int lowbit(int x) {
        return x & -x;
    }

    void add(int x, int y) {
        while (x <= n) {
            l[x] += y;
            x += lowbit(x);
        }
    }

    int cal(int x) {
        int ans = 0;
        while (x > 0) {
            ans += l[x];
            x -= lowbit(x);
        }
        return ans;
    }

private:
    vector<int> l;
    int n;
};

int solveTechGuide() {
    int n, m;
    cin >> n >> m;
    vector<int> op(m), x(m), y(m);
    for (int i = 0; i < m; ++i) {
        cin >> op[i];
    }
    for (int i = 0; i < m; ++i) {
        cin >> x[i];
    }
    for (int i = 0; i < m; ++i) {
        cin >> y[i];
    }

    BinaryIndexedTree tree(n);
    vector<int> ans;
    for (int i = 0; i < m; ++i) {
        if (op[i] == 1) {
            ans.push_back(tree.cal(y[i]) - tree.cal(x[i]-1));
        } else {
            int cur = tree.cal(x[i]) - tree.cal(x[i]-1);
            tree.add(x[i], y[i] - cur);
        }
    }
    for (int i = 0; i < ans.size(); ++i) {
        cout << ans[i] << " ";
    }
    return 0;
}
int main(){return solveTechGuide();}
```
