# 逐个反转字符串中的单词

## 题目

### 题目描述

反转字符串中的单词，单词按空格分隔，然后输出字符串， 相对顺序不变。

字符串只含ASCII可打印字符，空格保持原位置，包括连续空格和首尾空格。Java函数入口ReverseString(originStr)；C++输入一整行并输出结果，长度不超过100000。

## 题解

### 思路
单词之间的相对顺序不变，只反转每个单词内部的字符。扫描空格位置，把相邻空格之间的连续字符作为一个单词处理。

Java直接在字符数组中对每段使用双指针交换；遇到空格时不移动空格，因此连续空格及首尾空格都会保留。C++保留拆分、逐段反转再拼回的实现，空字段也参与拼接。

例如Hello world变为olleH dlrow。标点属于单词的一部分，也一起反转。总时间O(L)，空间O(L)。

#### Java

```java
class Solution {
 public String ReverseString(String originStr){return reverseTechGuide(originStr);}
 private String reverseTechGuide(String s){char[]a=s.toCharArray();int start=0;for(int end=0;end<=a.length;end++){if(end==a.length||a[end]==' '){for(int l=start,r=end-1;l<r;l++,r--){char t=a[l];a[l]=a[r];a[r]=t;}start=end+1;}}return new String(a);}
}
```

#### C++

```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

string reverseTechGuide(string originStr) {
    vector<string> words;
    string word = "";
    for (char c : originStr) {
        if (c == ' ') {
            words.push_back(word);
            word = "";
        } else {
            word += c;
        }
    }
    words.push_back(word);

    string result = "";
    for (int nextWordIndex = 0; nextWordIndex < words.size(); ++nextWordIndex) {
        vector<char> chars(words[nextWordIndex].begin(), words[nextWordIndex].end());
        reverse(chars.begin(), chars.end());
        for (char c : chars) {
            result += c;
        }
        if (nextWordIndex != words.size() - 1) {
            result += " ";
        }
    }
    return result;
}

int solveTechGuide() {
    string originStr;
    getline(cin,originStr);
    string reversedStr = reverseTechGuide(originStr);
    cout << reversedStr << endl;
    return 0;
}
int main(){return solveTechGuide();}
```
