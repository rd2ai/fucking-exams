# 两数之和的配对数

## 题目

### 题目描述
给定一个整数数组和目标值 m，统计满足 i<j 且 aᵢ+aⱼ=m 的下标对数。不同位置上的相同数分别计数。

### 整理后的输入输出接口
读入若干整数直到输入结束，最后一个整数是目标 m，前面的整数构成数组。输出合法下标对的数量。

### 整理样例
输入：
```text
1 1 2 3 4
```
输出：
```text
2
```
说明：目标为4，两个位置的1都能与3配对。

## 题解

### 思路
从左到右处理数组，用频次表保存已经出现过的数。当前值为 x 时，新增答案等于前面 m-x 的出现次数，然后再把 x 加入频次表。

先查询后加入，可以避免用同一个位置与自身配对；只看已经处理过的位置，则每一对只会在较后的位置被统计一次。重复值也会按频次正确累加。

输入元素用32位整数，补数、频次与总答案使用64位整数，避免两数相减和配对计数溢出。期望时间复杂度 O(n)，空间复杂度 O(n)。

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
    static void solveTechGuide(){
        Scanner sc=new Scanner(System.in);List<Integer> values=new ArrayList<>();while(sc.hasNextInt())values.add(sc.nextInt());
        if(values.isEmpty()){System.out.println(0);return;}long target=values.remove(values.size()-1),answer=0;Map<Long,Long> seen=new HashMap<>();
        for(int number:values){long value=number;answer+=seen.getOrDefault(target-value,0L);seen.put(value,seen.getOrDefault(value,0L)+1);}
        System.out.println(answer);
    }
}
```

#### C++

```cpp
#include <iostream>
#include <vector>
#include <unordered_map>
using namespace std;
void solveTechGuide(){
    vector<int> values;int x;while(cin>>x)values.push_back(x);if(values.empty()){cout<<0<<'\n';return;}
    long long target=values.back(),answer=0;values.pop_back();unordered_map<long long,long long> seen;
    for(int number:values){long long value=number;auto it=seen.find(target-value);if(it!=seen.end())answer+=it->second;seen[value]++;}
    cout<<answer<<'\n';
}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);solveTechGuide();}
```
