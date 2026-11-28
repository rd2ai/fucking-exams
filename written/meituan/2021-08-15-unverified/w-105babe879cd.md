# 小美的回文串构建

## 题目

### 题目描述
小美现在有一个字符串，小美现在想知道能不能通过在字符串的尾端增加若干字符使得整个字符串变成一个回文串。

回文串的定义：若一个字符串，对他正序遍历和倒序遍历得到的结果是完全一致的，就称它是一个回文串。例如 abcba 就是一个回文串，因为无论正序还是倒序都是一样的。

对于字符串 abaaca，显然在该字符串末尾继续补上三个字符 aba 就可以构成 abaacaaba，就可以把原字符串变成回文串。换句话说，最少补上三个字符。

你的任务就是找到使得原来的字符串变成回文串所需要的最少字符数量。

输入描述
一行一个字符串，代表小美交给你的字符串。

输出描述
一行一个整数，表示将小美给出的字符串变成回文字符串所需要添补的最少字符数量。

样例输入
abaaca

样例输出
3

## 题解

### 思路
只允许在末尾补字符，因此原串中未被补充部分配对的那一段，必须是一个回文后缀。若最长回文后缀长度为 L，只要把前 n-L 个字符倒序补到末尾，恰好就能得到回文串；任何更短的补法都要求存在更长回文后缀，所以最少补 n-L 个。

如何在线性时间求 L？令 r 为 s 的倒序，计算 r+分隔符+s 的 KMP 前缀函数。最后一个前缀函数值，正是 r 的前缀与 s 的后缀的最长匹配长度。r 的这一段是 s 对应后缀的倒序，匹配就说明该后缀是回文。

分隔符使用字符范围外的 -1，避免与输入字符冲突。时间、空间复杂度均为 O(n)；不要套用允许在任意位置插入字符的区间DP，那是另一道题。

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
    static int appendTechGuide(String s){
        int n=s.length();if(n==0)return 0;
        int[] text=new int[2*n+1],prefix=new int[2*n+1];
        for(int i=0;i<n;i++){text[i]=s.charAt(n-1-i);text[n+1+i]=s.charAt(i);}text[n]=-1;
        for(int i=1;i<text.length;i++){int j=prefix[i-1];while(j>0&&text[i]!=text[j])j=prefix[j-1];if(text[i]==text[j])j++;prefix[i]=j;}
        return n-prefix[text.length-1];
    }
    static void solveTechGuide(){Scanner sc=new Scanner(System.in);String s=sc.hasNextLine()?sc.nextLine():"";System.out.println(appendTechGuide(s));}

}
```

#### C++

```cpp
#include <iostream>
#include <string>
#include <vector>
using namespace std;
int appendTechGuide(const string&s){
    int n=static_cast<int>(s.size());if(n==0)return 0;
    vector<int> text(2*n+1),prefix(2*n+1);text[n]=-1;
    for(int i=0;i<n;i++){text[i]=static_cast<unsigned char>(s[n-1-i]);text[n+1+i]=static_cast<unsigned char>(s[i]);}
    for(size_t i=1;i<text.size();i++){int j=prefix[i-1];while(j>0&&text[i]!=text[j])j=prefix[j-1];if(text[i]==text[j])j++;prefix[i]=j;}
    return n-prefix.back();
}
class Solution{public:int minInsertions(string s){return appendTechGuide(s);}};
int main(){string s;getline(cin,s);cout<<appendTechGuide(s)<<'\n';}
```
