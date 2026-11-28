# 等外卖

## 题目

### 题目描述
小淘在饿了么上面点了一个外卖，饥肠辘辘的她等骑手等得望眼欲穿。

已知小淘在时刻t1点了外卖，饿了么上面显示预计送达时间为t2，实际送达时间为t3。请你判断外卖是否超时？

### 输入描述
第一行输入一个正整数t，代表询问次数。接下来的3*t行，每 3 行代表一次询问：第一行为点外卖的时刻t1，第二行为预计送达时间t2，第三行为实际送达时间t3。

保证骑手送外卖的预期花费时间和实际花费时间均不超过 2 小时。

1<=t<=100
### 输出描述
输出t行。如果超时则输出"Yes"，否则输出"No"。
### 样例
#### 输入

```text
3
18:00
19:05
19:05
23:00
00:21
00:23
23:05
00:05
23:58
```

#### 输出

```text
No
Yes
No
```

## 题解

### 思路
不要直接比较HH:MM的大小，跨午夜时00:23虽然小于23:00，却是下一天。把时间转成从当天00:00起的分钟数，再相对下单时刻计算经过时间：(送达分钟−下单分钟+1440)%1440。

题目保证预计与实际用时均不超过2小时，因此这个模一天的结果就是各自真实用时，不会混入多天歧义。实际用时严格大于预计用时才算超时，相等输出No。

每次询问时间、额外空间均O(1)，无需日期解析或系统时区。

#### Python

```python
import sys
def minutesTechGuide(s):
    h,m=map(int,s.split(':'));return h*60+m
def solveTechGuide():
    it=iter(sys.stdin.read().split());out=[]
    for _ in range(int(next(it))):
        order=minutesTechGuide(next(it));expected=(minutesTechGuide(next(it))-order)%1440;actual=(minutesTechGuide(next(it))-order)%1440;out.append('Yes' if actual>expected else 'No')
    print('\n'.join(out))
if __name__=='__main__':solveTechGuide()
```

#### C++

```cpp
#include <bits/stdc++.h>
using namespace std;
int minutesTechGuide(const string&s){return stoi(s.substr(0,2))*60+stoi(s.substr(3,2));}
int main(){int t;cin>>t;while(t--){string a,b,c;cin>>a>>b>>c;int order=minutesTechGuide(a),expected=(minutesTechGuide(b)-order+1440)%1440,actual=(minutesTechGuide(c)-order+1440)%1440;cout<<(actual>expected?"Yes":"No")<<"\n";}}
```
