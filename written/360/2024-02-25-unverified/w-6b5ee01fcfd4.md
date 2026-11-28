# 函数排列

## 题目

### 题目描述
你有一个长度为n的正整数序列，下标从1开始。对于这个序列，你需要统计整个序列的数字种类数，记种类数为m，之后对于每一种数字x，记其出现次数为Cx，设函数f(x)表示在序列中从左到右第[Cx/2]个数字x对应的下标（[y]表示对y向上取整，例如[0.5]=1，[2]=2)。最后你需要将所有f(x)按从小到大的顺序输出出来。

### 输入描述
第一行一个正整数n,表示序列长度
第二行n个由空格隔开的正整数a1,a2,.....an，表示该序列
1 ≤n ≤ 100000
1 ≤ ai < 10000
### 输出描述
第一行输出一个正整数m，表示序列中的数字种类数
第二行输出m个由空格隔开的正整数，分别表示从小到大的顺序排序之后的函数值，未尾不要输出多余空格。
### 样例
#### 输入

```
9
3 4 5 5 3 4 4 5 3
```

#### 输出

```
3
4 5 6
```
#### 样例说明
一共有3,4,5三种数字，其中f(3)=5，f(4)=6，f(5)=4 ，排序后就是4,5,6

## 题解

### 思路
为每种数字保存它按出现顺序排列的下标列表。若某数字出现C次，题目要第ceil(C/2)次的位置，换成从0开始的列表下标就是(C-1)/2。

对每种数字取出这一个位置，再把所有位置升序排序输出。偶数次时选中间两个位置中靠前的那个，例如出现4次就取第2次；这里不是对数值排序后取中位数。

下标从1开始记录，输出个数等于不同数字种类数。时间O(n+m log m)，空间O(n)，m为不同数字个数。

#### Java

```java
import java.util.*;

public class Main {
 public static void main(String[] args){solveTechGuide(args);}
    public static void solveTechGuide(String[] args) {
        Scanner scanner = new Scanner(System.in);
        int n = scanner.nextInt();
        int[] arr = new int[n];
        for (int i = 0; i < n; i++) {
            arr[i] = scanner.nextInt();
        }
        int[] res = calculateTechGuide(arr);
        System.out.println(res.length);
        StringJoiner out=new StringJoiner(" ");
        for(int val:res)out.add(String.valueOf(val));
        System.out.println(out);
    }

    private static int[] calculateTechGuide(int[] arr) {
        Map<Integer, Integer> counter = new HashMap<>();
        Map<Integer, List<Integer>> positions = new HashMap<>();
        int position = 1;
        for (int x : arr) {
            counter.put(x, counter.getOrDefault(x, 0) + 1);
            if (counter.get(x) == 1) {
                positions.put(x, new ArrayList<>(Collections.singletonList(position)));
            } else {
                positions.get(x).add(position);
            }
            position++;
        }

        int[] result = new int[counter.size()];
        int count = 0;
        for (int x : counter.keySet()) {
            int p = (counter.get(x) - 1) / 2 + 1;
            result[count] = positions.get(x).get(p - 1);
            count++;
        }

        Arrays.sort(result);
        return result;
    }
}
```

#### C++

```cpp
#include <iostream>
#include <vector>
#include <map>
#include <algorithm>

using namespace std;

vector<int> calculateTechGuide(const vector<int>& arr) {
    map<int, int> counter;
    map<int, vector<int>> positions;
    int position = 1;
    for (int x : arr) {
        counter[x] = counter[x] + 1;
        if (counter[x] == 1) {
            positions[x] = {position};
        } else {
            positions[x].push_back(position);
        }
        position++;
    }

    vector<int> result(counter.size());
    int count = 0;
    for (auto& pair : counter) {
        int p = (pair.second - 1) / 2 + 1;
        result[count] = positions[pair.first][p - 1];
        count++;
    }

    sort(result.begin(), result.end());
    return result;
}

int solveTechGuide() {
    int n;
    cin >> n;
    vector<int> arr(n);
    for (int i = 0; i < n; i++) {
        cin >> arr[i];
    }
    vector<int> res = calculateTechGuide(arr);
    cout << res.size() << endl;
    for(int i=0;i<(int)res.size();i++){if(i)cout<<' ';cout<<res[i];}
    cout<<"\n";
    return 0;
}
int main(){return solveTechGuide();}
```
