# 环形分发纸张

## 题目

### 整理题意
n 个小朋友围成一圈，每人有一个评分。每人至少分1张纸；若某人的评分严格高于任一相邻小朋友，他的纸张数也必须更多。评分相同没有额外要求。

求最少需要多少张纸。

### 整理后的输入输出接口
输入若干整数直到结束，依次表示环上的评分；输出最少纸张总数。

### 整理样例
输入：
```text
2 3 1
```
输出：
```text
6
```
说明：按原顺序可分2、3、1张。

## 题解

### 思路
先找一个评分最小的小朋友，把环从这里展开，并在末尾再放一个相同的起点。因为起点评分不大于左右邻居，它拿1张就不会违反规则，展开后也无需额外提高它的数量。

对展开序列做两遍：从左到右处理比左邻居评分高的情况，纸张数至少为左边+1；再从右到左处理比右邻居评分高的情况，用 max 保留两侧要求。

这两遍分别给出每个位置来自左、右的最低要求，取最大值就是必须满足且足够的最小数量。最后求和时去掉重复起点。只在普通线性答案上补一次首尾比较，可能还会影响更长的上坡链，不能保证正确。

时间、空间复杂度均为 O(n)，总张数使用64位整数。

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
    static void solveTechGuide(){
        Scanner sc=new Scanner(System.in);List<Integer> rating=new ArrayList<>();while(sc.hasNextInt())rating.add(sc.nextInt());int n=rating.size();
        if(n==0){System.out.println(0);return;}int start=0;for(int i=1;i<n;i++)if(rating.get(i)<rating.get(start))start=i;
        int[] value=new int[n+1],paper=new int[n+1];Arrays.fill(paper,1);for(int i=0;i<=n;i++)value[i]=rating.get((start+i)%n);
        for(int i=1;i<=n;i++)if(value[i]>value[i-1])paper[i]=paper[i-1]+1;
        for(int i=n-1;i>=0;i--)if(value[i]>value[i+1])paper[i]=Math.max(paper[i],paper[i+1]+1);
        long answer=0;for(int i=0;i<n;i++)answer+=paper[i];System.out.println(answer);
    }
}
```

#### C++

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
void solveTechGuide(){
    vector<int> rating;int x;while(cin>>x)rating.push_back(x);int n=rating.size();if(n==0){cout<<0<<'\n';return;}
    int start=min_element(rating.begin(),rating.end())-rating.begin();vector<int> value(n+1),paper(n+1,1);
    for(int i=0;i<=n;i++)value[i]=rating[(start+i)%n];
    for(int i=1;i<=n;i++)if(value[i]>value[i-1])paper[i]=paper[i-1]+1;
    for(int i=n-1;i>=0;i--)if(value[i]>value[i+1])paper[i]=max(paper[i],paper[i+1]+1);
    long long answer=0;for(int i=0;i<n;i++)answer+=paper[i];cout<<answer<<'\n';
}
int main(){solveTechGuide();}
```
