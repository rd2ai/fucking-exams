# 重排数组得到最大整数

## 题目

### 题目描述
给定一个int数组nums，排列每个数的顺序（每个数不可拆分，比如12不能拆成1和2）, 使之组成一个最大的整数。

注意：输出结果可能非常大，所以返回一个字符串而不是整数。

### 样例
#### 输入

```
[10,2]
```

#### 输出

```
"210"
```

1≤nums.length≤100000，0≤nums[i]≤10^9。函数入口largestNumber(nums)，所有元素都必须恰好使用一次。

## 题解

### 思路
比较两个数字x、y时，决定先后顺序的是字符串xy与yx，而不是数值大小或单独的字符串字典序。例如3与30应该比较330与303，所以3在前。

把每个数转为字符串，按x+y大于y+x的顺序排序，再依次拼接。若相邻两项顺序相反，交换它们只会让整体结果变大；排序后的序列不存在这种可改进的相邻对，因此得到最大拼接值。这种比较规则满足排序所需的一致性，相等时任意顺序都不影响结果。

若排在最前的是0，说明全为0，直接返回"0"。不把最终结果转为整数，避免溢出。n个数、每个数最多d位，时间O(n log n·d)，空间O(nd)。

#### Java

```java
import java.util.Arrays;
import java.util.Comparator;

class Solution {
    public String largestNumber(int[] nums) { return largestTechGuide(nums); }
    private String largestTechGuide(int[] nums) {
        // 按照此规则从大到小排序后拼接即可
        Comparator<String> customComparator = new Comparator<String>() {
            @Override
            public int compare(String x, String y) {
                return (x + y).compareTo(y + x);
            }
        };

        // 将整型数组转换为字符串数组
        String[] numStrings = new String[nums.length];
        for (int i = 0; i < nums.length; i++) {
            numStrings[i] = String.valueOf(nums[i]);
        }

        // 排序
        Arrays.sort(numStrings, customComparator.reversed());

        // 将排序后的字符串数组连接成一个字符串
        StringBuilder sb = new StringBuilder();
        for (String numString : numStrings) {
            sb.append(numString);
        }

        // 返回最终结果
        String result = sb.toString();
        // 处理结果前导零
        if (result.charAt(0) == '0') {
            return "0";
        }
        return result;
    }
}
```

#### C++

```cpp
#include <vector>
#include <string>
#include <algorithm>

using namespace std;

class Solution {
public:
    string largestNumber(vector<int>& nums) {return largestTechGuide(nums);}
    string largestTechGuide(vector<int>& nums) {
        // 自定义比较函数
        auto cmp = [](const string& x, const string& y) {
            return (x + y) > (y + x);
        };

        // 将整型数组转换为字符串数组
        vector<string> numStrings(nums.size());
        for (int i = 0; i < nums.size(); ++i) {
            numStrings[i] = to_string(nums[i]);
        }

        // 排序
        sort(numStrings.begin(), numStrings.end(), cmp);

        // 将排序后的字符串数组连接成一个字符串
        string result;
        for (const string& numString : numStrings) {
            result += numString;
        }

        // 处理结果前导零
        if (result[0] == '0') {
            return "0";
        }
        return result;
    }
};
```
