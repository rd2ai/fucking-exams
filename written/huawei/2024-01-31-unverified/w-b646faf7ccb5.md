# 超过半数的嫌疑人

## 题目

### 题目描述
民警侦办某商场店面盗窃率时，通过人脸识别针对嫌疑人进行编号1-100000。现在民警在监控记录中发现某个嫌疑人在被盗店面出现的次数超过了所有嫌疑人总出现次数的一半，请帮助民警尽可能高效地找到该嫌疑人的编号。

### 输入描述
给定一个嫌疑人的标号数组men，其中1<length(men)<1000，嫌疑人编号满足1<=men[i]<=100000
### 输出描述
返回出现次数超过一半的嫌疑人的编号。

如果总次数是偶数，例如4，则需要超过2次即最少3次，如果总次数是奇数，例如5，则需要超过2.5，满足条件最少是3次。若没有嫌疑人满足该条件，返回0。
### 样例
#### 输入

```
1,1,2,2,3,3
```

#### 输出

```
0
```
#### 样例说明
第一行是嫌疑人出现记录，代表1号、2号和3号嫌疑人各出现2次因为各个嫌疑人均只出现2次，未超过6次的一半，因此没有嫌疑人满足要求，输出0。

## 题解

### 思路
用哈希表统计每个编号出现次数，找到次数严格大于n/2的编号就返回；没有则输出0。满足条件的编号最多一个，因为两个编号都超过一半会使总次数超过n。

n/2使用整数除法即可：n为奇数时，次数>floor(n/2)恰好等价于超过一半。不能把“等于一半”误判为满足。

哈希统计期望时间O(n)、空间O(n)。若进一步要求常数额外空间，可用摩尔投票找候选，再遍历一次确认频次；未保证多数存在时不能省略验证。

#### Java

```java
import java.util.HashMap;
import java.util.Map;
import java.util.Scanner;

public class Main {
 public static void main(String[] args){solveTechGuide(args);}
    public static void solveTechGuide(String[] args) {
        Scanner scanner = new Scanner(System.in);
        String[] input = scanner.nextLine().split(",");
        int[] nums = new int[input.length];

        for (int i = 0; i < input.length; i++) {
            nums[i] = Integer.parseInt(input[i]);
        }

        Map<Integer, Integer> counter = new HashMap<>();
        for (int num : nums) {
            counter.put(num, counter.getOrDefault(num, 0) + 1);
        }

        for (int k : counter.keySet()) {
            if (counter.get(k) > nums.length / 2) {
                System.out.println(k);
                return;
            }
        }

        System.out.println(0);
    }
}
```

#### C++

```cpp
#include <iostream>
#include <vector>
#include <unordered_map>

using namespace std;

int solveTechGuide() {
    string input;
    getline(cin, input);
    vector<int> nums;

    size_t pos = 0;
    while ((pos = input.find(',')) != string::npos) {
        nums.push_back(stoi(input.substr(0, pos)));
        input.erase(0, pos + 1);
    }
    nums.push_back(stoi(input));

    unordered_map<int, int> counter;
    for (int num : nums) {
        counter[num]++;
    }

    for (const auto& entry : counter) {
        if (entry.second > nums.size() / 2) {
            cout << entry.first << endl;
            return 0;
        }
    }

    cout << 0 << endl;
    return 0;
}
int main(){return solveTechGuide();}
```
