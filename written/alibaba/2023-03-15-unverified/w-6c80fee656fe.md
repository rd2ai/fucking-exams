# 乘二除二的最小极差

## 题目

### 题目描述
给定一个大小为n的数组，你需要选择恰好k个元素使每个元素分别进行一次如下操作:

1.使该元素乘2。

2.使该元素除以2向下取整。

请注意，对于每个元素只能进行两种操作中的一种，且只能操作一次。

你需要使得K次操作后，数组的极差尽可能小。请你求出这个最小的极差。 提示:数组的极差指数组的最大值减去最小值

### 输入描述
第一行输入两个正整数n和k，代表数组长度以及选择的元素数量。

第二行输入n个元素，代表给定的数组。

1 < n < 10^5

1 ≤ ai < 10^9

```text
3 2
2 1 5
```

### 输出描述

k次操作后，数组极差的最小值.

```text
0
```

选择数量满足 0≤k≤n；必须恰好操作 k 个不同元素。

## 题解

### 思路
每个元素只有三种候选结果：不操作得到 aᵢ，操作后得到 floor(aᵢ/2) 或 2aᵢ。把所有候选结果排序，问题就变成：找到最窄的数值区间，使每个元素都能在里面选到一个结果，并且能恰好选出 k 个“操作后”的结果。

对一个候选区间，统计三件事：

1. 是否覆盖全部 n 个元素，否则有元素无处可选。
2. 有多少元素只有操作后的结果落在区间内——这些元素必须操作，记为 forced。
3. 有多少元素至少有一种操作后结果落在区间内——最多可操作这么多，记为 available。

区间可行当且仅当覆盖全部元素，且 forced≤k≤available。中间那些既能不操作、又能操作的元素可以自由选择，因而这个条件也充分。

用双指针维护候选区间。右端扩展到可行后，尽量右移左端并记录宽度。每个候选点最多进出窗口一次，时间复杂度 O(n log n)，空间复杂度 O(n)。

#### Python

```python
import sys

def solveTechGuide():
    data=iter(map(int,sys.stdin.buffer.read().split()));n,k=next(data),next(data)
    events=[]
    for i in range(n):
        value=next(data)
        events.extend(((value,i,0),(value//2,i,1),(value*2,i,1)))
    events.sort()
    unchanged=[0]*n;changed=[0]*n
    covered=forced=available=0
    def updateTechGuide(event,delta):
        nonlocal covered,forced,available
        _,i,operation=event
        covered-=int(unchanged[i]+changed[i]>0)
        forced-=int(unchanged[i]==0 and changed[i]>0)
        available-=int(changed[i]>0)
        if operation:changed[i]+=delta
        else:unchanged[i]+=delta
        covered+=int(unchanged[i]+changed[i]>0)
        forced+=int(unchanged[i]==0 and changed[i]>0)
        available+=int(changed[i]>0)
    left=0;answer=float('inf')
    for right,event in enumerate(events):
        updateTechGuide(event,1)
        while covered==n and forced<=k<=available:
            answer=min(answer,event[0]-events[left][0])
            updateTechGuide(events[left],-1);left+=1
    print(answer)

if __name__=='__main__':solveTechGuide()
```

#### C++

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <limits>
using namespace std;
struct EventTechGuide{long long value;int id,operation;};
void solveTechGuide(){
    int n,k;cin>>n>>k;vector<EventTechGuide> events;events.reserve(3*n);
    for(int i=0;i<n;i++){long long x;cin>>x;events.push_back({x,i,0});events.push_back({x/2,i,1});events.push_back({x*2,i,1});}
    sort(events.begin(),events.end(),[](const EventTechGuide&a,const EventTechGuide&b){return a.value<b.value;});
    vector<int> unchanged(n),changed(n);int covered=0,forced=0,available=0;
    auto updateTechGuide=[&](const EventTechGuide&e,int delta){
        int i=e.id;covered-=unchanged[i]+changed[i]>0;forced-=unchanged[i]==0&&changed[i]>0;available-=changed[i]>0;
        if(e.operation)changed[i]+=delta;else unchanged[i]+=delta;
        covered+=unchanged[i]+changed[i]>0;forced+=unchanged[i]==0&&changed[i]>0;available+=changed[i]>0;
    };
    size_t left=0;long long answer=numeric_limits<long long>::max();
    for(size_t right=0;right<events.size();right++){
        updateTechGuide(events[right],1);
        while(covered==n&&forced<=k&&k<=available){
            answer=min(answer,events[right].value-events[left].value);
            updateTechGuide(events[left],-1);left++;
        }
    }
    cout<<answer<<'\n';
}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);solveTechGuide();}
```
