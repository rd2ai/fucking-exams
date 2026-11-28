# M和T字符数量最大值

## 题目

### 题目描述
MT 是美团的缩写，因此小美很喜欢这两个字母。

现在小美拿到了一个仅由大写字母组成字符串，她可以最多操作k次，每次可以修改任意一个字符。小美想知道，操作结束后最多共有多少个'M'和'T'字符？
### 输入描述
第一行输入两个正整数，代表字符串长度和操作次数。第二行输入一个长度为的、仅由大写字母组成的字符串。1<=k<=n<=10^5

### 输出描述
输出操作结束后最多共有多少个'M'和'T'字符。

### 样例
#### 输入

```
5 2
MTUAN
```

#### 输出

```
4
```
#### 样例说明
修改第三个和第五个字符，形成的字符串为 MTTAM，这样共有 4 个'M'和'T'。

## 题解

### 思路
先统计已有M、T的总数cnt。每次修改最多把一个其他字母变成M或T，使总数增加1，因此最多增加min(k,n-cnt)，答案为min(n,cnt+k)。

不需要区分新增的是M还是T，也没有“MT必须相邻”的条件。允许少于k次操作，原来已是M或T的字符不用改。时间O(n)，额外空间O(n)为原Java正则生成的字符串；逐字符统计可降为O(1)。

#### Java

```java
import java.util.Scanner;

public class Main {
 public static void main(String[] args){solveTechGuide(args);}
    public static void solveTechGuide(String[] args) {
        Scanner scanner = new Scanner(System.in);
        int n = scanner.nextInt();
        int k = scanner.nextInt();
        scanner.nextLine();
        String string = scanner.nextLine();

        int cnt = string.replaceAll("[^MT]", "").length();
        System.out.println(cnt + Math.min(k, n - cnt));
    }
}
```

#### C++

```cpp
#include <iostream>
#include <string>
#include <algorithm>

using namespace std;

int solveTechGuide() {
    int n, k;
    cin >> n >> k;
    cin.ignore();
    string str;
    getline(cin, str);

    int cnt = count(str.begin(), str.end(), 'M') + count(str.begin(), str.end(), 'T');
    cout << cnt + min(k, n - cnt) << endl;

    return 0;
}
int main(){return solveTechGuide();}
```
