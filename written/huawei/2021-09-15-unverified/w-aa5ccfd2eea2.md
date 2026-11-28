# 火车票销售的最大收益

## 题目

### 整理题意
列车依次经过1～5站，只有一个座位。乘客申请从from站坐到to站，占用其间所有区间；不能同时接纳占用同一区间的两名乘客。

单段、两段、三段、四段票价分别为100、180、240、280。选择部分乘客，使总收益最大，输出被选乘客名字。

### 输入描述
每行“名字,起点,终点”，直到输入结束，1≤起点<终点≤5。

### 输出描述
按乘车先后输出一种最优方案的名字，空格分隔。

### 示例
输入：
```text
a,1,5
b,1,3
c,3,5
```
输出：
```text
b c
```

## 题解

### 思路
座位只有一个，选中的乘车区间不能重叠，但前一人在某站下车、后一人在同站上车是允许的。

设dp[t]为行驶到t站时能得到的最大收益。可以不卖以t结尾的票，继承dp[t-1]；也可以选择某名from→t的乘客，收益为dp[from]+票价。

按终点站从小到大计算，并保存对应的乘客序列。这样也允许中途空座，不会漏掉必须先不卖某段才能获利的方案。

因为只有5站，分组后时间复杂度 O(乘客数)，保存输入空间 O(乘客数)。

#### C++

```cpp
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
struct Guest{string name;int from;};
void solveTechGuide(){vector<Guest> end[6];string line;while(cin>>line){stringstream ss(line);string name,a,b;getline(ss,name,',');getline(ss,a,',');getline(ss,b,',');end[stoi(b)].push_back({name,stoi(a)});}int price[]={0,100,180,240,280},dp[6]={};vector<string> path[6];for(int t=2;t<=5;t++){dp[t]=dp[t-1];path[t]=path[t-1];for(auto g:end[t])if(dp[g.from]+price[t-g.from]>dp[t]){dp[t]=dp[g.from]+price[t-g.from];path[t]=path[g.from];path[t].push_back(g.name);}}for(size_t i=0;i<path[5].size();i++){if(i)cout<<' ';cout<<path[5][i];}cout<<'\n';}
int main(){solveTechGuide();}
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
    static class Guest{String name;int from;Guest(String n,int f){name=n;from=f;}}
    static void solveTechGuide(){Scanner sc=new Scanner(System.in);List<Guest>[] end=new ArrayList[6];for(int i=0;i<6;i++)end[i]=new ArrayList<>();while(sc.hasNext()){String[] s=sc.next().split(",");end[Integer.parseInt(s[2])].add(new Guest(s[0],Integer.parseInt(s[1])));}int[] price={0,100,180,240,280};long[] dp=new long[6];List<String>[] path=new ArrayList[6];path[1]=new ArrayList<>();for(int t=2;t<=5;t++){dp[t]=dp[t-1];path[t]=new ArrayList<>(path[t-1]);for(Guest g:end[t])if(dp[g.from]+price[t-g.from]>dp[t]){dp[t]=dp[g.from]+price[t-g.from];path[t]=new ArrayList<>(path[g.from]);path[t].add(g.name);}}System.out.println(String.join(" ",path[5]));}

}
```
