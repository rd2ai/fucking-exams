# 玻璃球计分

## 题目

### 题目描述
小华有根绳子，上面穿了很多玻璃球，玻璃球由红绿蓝三种颜色组成，其中红色球1分，绿色球2分，蓝色球3分，现在对同颜色连在一起的球有一个积分奖励规则当这个球与前面1个球颜色相同会给此球奖励1分，当这个球与前面2个球的颜色都相同会给此球奖励2分，以此类推，当这个球与前面3个球的颜色都相同会给此球奖励3分。

现在请从前往后计算这串玻璃球的累计分数。其中红色玻璃球用字符r表示，绿色玻璃球用字符g表示，蓝色玻璃球用字符b 表示

### 输入描述
1个string由r、g、b组成的字符串

1<=string.length<=10000
### 输出描述
经过计算后的得分
### 样例
#### 输入
```
rgb
```
#### 输出

```
6
```
#### 样例说明
1+2+3=6

奖励不封顶：同色连续段内第j个球额外获得j-1分。

## 题解

### 思路
维护当前同色连续段中，当前球之前已有的同色球数cnt。颜色与前一个相同就cnt加1，否则重置为0。当前球得分为颜色基础分加cnt。

因此同色长度L的一整段，奖励总和是0+1+…+(L-1)，而不是只对相邻一对加分，也不是把各种长度的奖励再叠加一次。不同颜色会中断奖励。

扫描一次即可，时间O(n)，额外空间O(1)。n≤10000时原int足够，保留实现。

#### Java

```java
import java.util.Scanner;

public class Main {
 public static void main(String[] args){solveTechGuide(args);}
    public static void solveTechGuide(String[] args) {
        Scanner scanner = new Scanner(System.in);
        String s = scanner.next();
        char prec = 'a';
        int cnt = 0, res = 0;

        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c == prec) {
                cnt++;
                res += (c == 'r') ? 1 + cnt : (c == 'g') ? 2 + cnt : 3 + cnt;
            } else {
                cnt = 0;
                prec = c;
                res += (c == 'r') ? 1 : (c == 'g') ? 2 : 3;
            }
        }

        System.out.println(res);
    }
}
```

#### C++

```cpp
#include <iostream>
using namespace std;

int solveTechGuide() {
    string s;
    cin >> s;
    char prec = 'a';
    int cnt = 0, res = 0;

    for (int i = 0; i < s.length(); i++) {
        char c = s[i];
        if (c == prec) {
            cnt++;
            res += (c == 'r') ? 1 + cnt : (c == 'g') ? 2 + cnt : 3 + cnt;
        } else {
            cnt = 0;
            prec = c;
            res += (c == 'r') ? 1 : (c == 'g') ? 2 : 3;
        }
    }

    cout << res << endl;
    return 0;
}
int main(){return solveTechGuide();}
```
