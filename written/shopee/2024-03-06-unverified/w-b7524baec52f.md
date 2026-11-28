# 嵌套重复字符串解码

## 题目

### 题目描述
给定有效编码字符串，规则为k{string}：把大括号内解码后的内容重复k次。允许嵌套，普通小写字母可直接拼接。数字只表示重复次数，必须紧接{，不允许2a。

### 函数说明
实现decodeString(s)，返回解码后的字符串。输入无空格，括号严格匹配。1≤输入长度≤2000，1≤k≤100000，嵌套深度≤100，最终解码长度≤200000。

### 示例
输入：
```text
2{a3{b}}
```
输出：
```text
abbbabbb
```

## 题解

### 思路
每进入一层大括号，都要暂存进入前已经得到的字符串和这一层的重复次数。用两个栈保存它们，current只构造当前层内容。

遇到数字时累积多位次数；遇到{时把外层current与次数入栈，清空当前层；遇到}时，当前层已完全解码，弹出外层，将当前结果重复对应次数后接回去。普通字母直接追加。

闭合最内层时先完成重复，外层再重复已经解码的结果，自然处理嵌套。数字只用于紧邻其后的{，不是输出字符，也不能直接写成2a。

设最终输出长度M、嵌套深度D，直接构造的时间宽松上界O(输入长度+DM)，空间O(输入长度+M)。保留decodeString评测入口，不依赖Java11的String.repeat。

#### Java

```java
import java.util.*;
public class Solution {
 public String decodeString(String s){return decodeTechGuide(s);}
 private String decodeTechGuide(String s){ArrayDeque<StringBuilder>texts=new ArrayDeque<>();ArrayDeque<Integer>counts=new ArrayDeque<>();StringBuilder current=new StringBuilder();int number=0;for(char c:s.toCharArray()){if(c>='0'&&c<='9')number=number*10+c-'0';else if(c=='{'){texts.push(current);counts.push(number);current=new StringBuilder();number=0;}else if(c=='}'){String child=current.toString();current=texts.pop();int count=counts.pop();for(int i=0;i<count;i++)current.append(child);}else current.append(c);}return current.toString();}
}
```

#### C++

```cpp
#include <bits/stdc++.h>
using namespace std;
class Solution {
 string decodeTechGuide(const string&s){vector<string>texts;vector<int>counts;string current;int number=0;for(char c:s){if(c>='0'&&c<='9')number=number*10+c-'0';else if(c=='{'){texts.push_back(move(current));counts.push_back(number);current.clear();number=0;}else if(c=='}'){string child=move(current);current=move(texts.back());texts.pop_back();int count=counts.back();counts.pop_back();for(int i=0;i<count;i++)current+=child;}else current+=c;}return current;}
public:string decodeString(string s){return decodeTechGuide(s);}
};
```
