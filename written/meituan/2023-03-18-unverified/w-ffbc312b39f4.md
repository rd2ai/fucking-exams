# 回文串

## 题目

### 题目描述
现在小美获得了一个字符串。小美想要使得这个字符串是回文串。

小美找到了你。你可以将字符串中至多两个位置改为任意小写英文字符’a’-‘z’

你的任务是帮助小美在当前制约下，获得字典序最小的回文字符串。

数据保证能在题目限制下形成回文字符串。

注：回文字符串：即一个字符串从前向后和从后向前是完全一致的字符串。

例如字符串abcba, aaaa, acca都是回文字符串。字符串abcd, acea都不是回文字符串。

### 输入描述
一行，一个字符串。字符串中仅由小写英文字符构成。

保证字符串不会是空字符串。

字符串长度介于 [1, 100000] 之间。

```text
acca
```

### 输出描述
一行，一个在题目条件限制下所可以获得的字典序最小的回文字符串。

```text
aaaa
```

## 题解

### 思路
先找出左右对应但不同的字符对，每对至少要修改一次。题目保证有解，因此这样的字符对最多两对。

- 两对不同：两次修改都必须用于消除冲突，每对统一为其中较小的字符。
- 一对不同：若较小字符不是a，直接把这一对都改成a；否则只需修改另一个字符，剩余一次可把奇数长度串的中心改成a。
- 没有冲突：从左到右找到第一对不是a的字符，把两端都改成a；若只有中心需要修改，则改中心。

字典序由最靠左的不同位置决定，所以在保证回文的前提下，优先降低左侧字符。时间O(n)，额外空间O(n)。

#### Java

```java
import java.util.*;

public class Main {
 public static void main(String[] args){solveTechGuide(args);}
    public static void solveTechGuide(String[] args) {
        Scanner scanner = new Scanner(System.in);
        String str = scanner.next();
        char[] s = str.toCharArray();
        int l = 0, r = s.length - 1, res = 2;
        List<int[]> tmp = new ArrayList<>();
        while (l < r) {
            if (s[l] != s[r]) {
                tmp.add(new int[]{l, r});
            }
            l++;
            r--;
        }
        if (tmp.size() == 2) {
            s[tmp.get(0)[0]] = (char) Math.min(s[tmp.get(0)[0]], s[tmp.get(0)[1]]);
            s[tmp.get(0)[1]] = (char) Math.min(s[tmp.get(0)[0]], s[tmp.get(0)[1]]);
            s[tmp.get(1)[0]] = (char) Math.min(s[tmp.get(1)[0]], s[tmp.get(1)[1]]);
            s[tmp.get(1)[1]] = (char) Math.min(s[tmp.get(1)[0]], s[tmp.get(1)[1]]);
        } else if (tmp.size() == 1) {
            char c = (char) Math.min(s[tmp.get(0)[0]], s[tmp.get(0)[1]]);
            if (c != 'a') {
                s[tmp.get(0)[0]] = 'a';
                s[tmp.get(0)[1]] = 'a';
            } else {
                s[tmp.get(0)[0]] = 'a';
                s[tmp.get(0)[1]] = 'a';
                if (s.length % 2 == 1) {
                    s[s.length / 2] = 'a';
                }
            }
        } else {
            l = 0;
            r = s.length - 1;
            int cnt = 2;
            while (cnt > 0 && l <= r) {
                if (s[l] != 'a') {
                    s[l] = 'a';
                    s[r] = 'a';
                    cnt -= 2;
                }
                l++;
                r--;
            }
        }
        System.out.println(String.valueOf(s));
    }
}
```

#### C++

```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

int solveTechGuide() {
    string str;
    cin >> str;
    vector<char> s(str.begin(), str.end());
    int l = 0;
    int r = s.size() - 1;
    int res = 2;
    vector<vector<int>> tmp;
    while (l < r) {
        if (s[l] != s[r]) {
            tmp.push_back({l,r});
        }
        l++;
        r--;
    }
    if (tmp.size() == 2) {
        s[tmp[0][0]] = min(s[tmp[0][0]],s[tmp[0][1]]);
        s[tmp[0][1]] = min(s[tmp[0][0]],s[tmp[0][1]]);
        s[tmp[1][0]] = min(s[tmp[1][0]],s[tmp[1][1]]);
        s[tmp[1][1]] = min(s[tmp[1][0]],s[tmp[1][1]]);
    } else if (tmp.size() == 1) {
        char c = min(s[tmp[0][0]],s[tmp[0][1]]);
        if (c != 'a') {
            s[tmp[0][0]] = 'a';
            s[tmp[0][1]] = 'a';
        } else {
            s[tmp[0][0]] = 'a';
            s[tmp[0][1]] = 'a';
            if (s.size() % 2 == 1) {
                s[s.size() / 2] = 'a';
            }
        }
    } else {
        l = 0;
        r = s.size() - 1;
        int cnt = 2;
        while (cnt > 0 && l <= r) {
            if (s[l] != 'a') {
                s[l] = 'a';
                s[r] = 'a';
                cnt -= 2;
            }
            l++;
            r--;
        }
    }
    for (auto ch : s) {
        cout << ch;
    }
    return 0;
}
int main(){return solveTechGuide();}
```
