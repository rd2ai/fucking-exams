# 翻转石头激活魔法

## 题目

### 题目描述
n块石头各有正反两面数字，初始正面朝上。可将若干石头翻到反面，若某数字朝上的石头数量严格超过n/2，则魔法激活。求最少翻面次数，无解输出-1。

### 输入描述
先输入n，再输入n个正面数字和n个反面数字。

### 输出描述
输出最少翻面次数或-1。

## 题解

### 思路
激活所需数量为floor(n/2)+1，偶数n时也必须严格超过一半，不能只取ceil(n/2)。

对每个数字统计两项：正面已经有多少块、两面任一面能出现它的石头一共有多少块。同一块两面相同时只统计一次可用数量。

若可用数不足目标，就不可能；否则保留已有正面，只需把另外若干块翻过来，次数为max(0,目标-正面数)。枚举所有出现的数字取最小即可。

期望时间复杂度 O(n)，空间复杂度 O(不同数字数)。

#### C++

```cpp
#include <iostream>
#include <algorithm>
#include <vector>
#include <limits.h>
#include <unordered_map>
using namespace std;
// 翻石头
int solveTechGuide() {
    int N;
    cin >> N;
    vector<long long> nums1(N);
    vector<long long> nums2(N);
    unordered_map<long long, int> map1;
    unordered_map<long long, int> map0;
    long long num;
    for (int i=0; i<N; ++i) {
        cin >> num;
        map1[num]++;
        nums1[i] = num;
    }
    map0 = map1;
    for (int i=0; i<N; ++i) {
        cin >> num;
        nums2[i] = num;
        if (nums1[i] != num) {
            map0[num]++;
        }
    }
    int ret = INT_MAX;
    int target = N/2+1;
    for (auto& item : map0) {
        if (item.second < target) continue;
        int have = map1[item.first];
        if (have >= target) {
            ret = 0;
            break;
        }
        else {
            ret = min(ret, target-have);
        }
    }
    ret = ret==INT_MAX? -1 : ret;
    cout << ret << endl;
    return 0;
}
int main(){return solveTechGuide();}
```

#### Java

```java
import java.util.HashMap;
import java.util.HashSet;
import java.util.Scanner;

public class Main {

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int up[] = new int[n];
        int down[] = new int[n];
        for (int i = 0; i < n; i++) {
            up[i] = sc.nextInt();
        }
        for (int i = 0; i < n; i++) {
            down[i] = sc.nextInt();
        }
        System.out.println(minOpsTechGuide(n,up,down));
    }

    public static int minOpsTechGuide(int n, int[] up, int[] down){
        HashMap<Integer,Integer> allMap = new HashMap<>();
        HashMap<Integer,Integer> upMap = new HashMap<>();
        //先统计个数
        for (int i = 0; i < n; i++) {
            //两面相同统计一次
            allMap.put(up[i],allMap.getOrDefault(up[i],0)+1);
            if(up[i]!=down[i]){
                allMap.put(down[i],allMap.getOrDefault(down[i],0)+1);
            }
            upMap.put(up[i],upMap.getOrDefault(up[i],0)+1);
        }

        int target = n/2+1;
        int ans = n+1;
        for (Integer key : allMap.keySet()) {
            if(allMap.get(key)>=target){
                ans = Math.min(ans,upMap.getOrDefault(key,0)>=target?0:target-upMap.getOrDefault(key,0));
            }
        }
        return ans==n+1?-1:ans;
    }
}
```
