# 等权切字符串

## 题目

### 题目描述
小蚁定义一个字符串的权值是：字符串辅音数量和元音数量的差的绝对值。 例如，“arcaea"的权值是 2，因为有4个元音，2 个辅音权值为4-2 = 2.现在小蚁拿到了一个字符串，她想把这个字符串切成两个非空字符串，需要满足两个字符串的权值相等。小蚁想知道，有多少种不同的切割方式?

我们定义，元音有"aeiou"这五种，其余字母均为辅音,
### 输入描述
一个仅包含小写字母的字符串，长度不超过 200000
### 输出描述
切割方案数。
### 样例
#### 输入

```
arcaea
```

#### 输出

```
2
```
#### 样例说明
方案 1："a"和"rcaea"，权值均为 1。
方案 2："arcae"和"a"，权值均为 1。

## 题解

### 思路
前缀统计元音数。枚举切在第i个字符之后，左右长度分别为i、n-i，元音数分别为prefix[i]、prefix[n]-prefix[i]，辅音数就是各自长度减元音数。

分别取“元音数−辅音数”的绝对值，若相等就计一次。只枚举i=1到n-1，保证两段非空，长度1时答案为0。

也可把元音记+1、辅音记-1，设全串和T、左侧和P，条件变成|P|=|T-P|；T=0时所有切法都合法，否则要求2P=T。原前缀计数实现同样正确。时间O(n)，空间O(n)。

#### Java

```java
import java.util.Scanner;

public class Main {
 public static void main(String[] args){solveTechGuide(args);}
    public static void solveTechGuide(String[] args) {
        Scanner scanner = new Scanner(System.in);
        String str = scanner.next();

        int n = str.length();
        int[] pres = new int[n + 1];

        for (int i = 1; i <= n; i++) {
            pres[i] += pres[i - 1];
            if (isVowelTechGuide(str.charAt(i - 1))) {
                pres[i]++;
            }
        }

        int ans = 0;
        for (int i = 0; i < n - 1; i++) {
            int left = Math.abs(pres[i + 1] - (i + 1 - pres[i + 1]));
            int right = Math.abs(pres[n] - pres[i + 1] - (n - 1 - i - pres[n] + pres[i + 1]));
            if (left == right) {
                ans++;
            }
        }

        System.out.println(ans);
    }

    private static boolean isVowelTechGuide(char c) {
        return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
    }
}
```

#### C++

```cpp
#include <iostream>
#include <string>
#include <vector>
#include <cstdlib>

using namespace std;

bool isVowelTechGuide(char c) {
    return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
}

int solveTechGuide() {
    string str;
    cin >> str;

    int n = str.length();
    vector<int> pres(n + 1,0);

    for (int i = 1; i <= n; i++) {
        pres[i] += pres[i - 1];
        if (isVowelTechGuide(str[i - 1])) {
            pres[i]++;
        }
    }

    int ans = 0;
    for (int i = 0; i < n - 1; i++) {
        int left = abs(pres[i + 1] - (i + 1 - pres[i + 1]));
        int right = abs(pres[n] - pres[i + 1] - (n - 1 - i - pres[n] + pres[i + 1]));
        if (left == right) {
            ans++;
        }
    }

    cout << ans << endl;
    return 0;
}
int main(){return solveTechGuide();}
```
