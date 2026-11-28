# 优先规则字符串压缩

## 题目

### 整理题意
压缩只含小写字母的字符串，按以下规则从左到右处理，输出结果不再二次压缩：

1. 优先找最靠左的重复连续子串块，单个重复单元至少2个字符，且不能全是同一字符。
2. 同一起点有多个重复块时，先选覆盖原串总长度最长的；仍相同时选重复单元最短的。
3. 将选中单元转大写，再接重复次数。例如abcabcabc→ABC3。
4. 没有被上述块覆盖的普通片段，才按单字符游程压缩；只有压缩后更短才采用，例如aaa→a3，aa仍保留aa。

输入长度不超过200。

### 输入输出
输入一行字符串，输出压缩结果。

### 示例
输入：
```text
aaaabcaabcaabcaabc
```
输出：
```text
aaAABC4
```

## 题解

### 思路
先定位要保护的重复子串块，再压缩两块之间的普通字符段。若一开始就压缩字符游程，可能破坏后面本应整体压缩的重复块，例如样例开头连续a的一部分属于AABC。

对候选起点枚举重复单元长度，数出连续重复次数，按覆盖长度、单元长度的规则选优。找到最左块后，输出它前面的游程压缩结果，再输出大写单元和次数，继续处理剩余原串。

规则只作用于原串，不对输出的大写字母和数字递归处理，避免优先级循环。直接比较的最坏时间复杂度O(n³)，输出和临时字符串空间O(n)，适合本题短字符串。

#### C++

```cpp
#include <iostream>
#include <string>
#include <cctype>
using namespace std;
string runTechGuide(const string&s){string out;for(size_t i=0;i<s.size();){size_t j=i+1;while(j<s.size()&&s[j]==s[i])j++;string encoded=string(1,s[i])+to_string(j-i);if(encoded.size()<j-i)out+=encoded;else out+=s.substr(i,j-i);i=j;}return out;}
void solveTechGuide(){string s,out;cin>>s;int n=s.size(),cursor=0;while(cursor<n){int start=-1,bestLen=0,bestCount=0,bestSpan=0;for(int pos=cursor;pos<n&&start<0;pos++){int length=0,times=0,span=0;for(int len=2;pos+2*len<=n;len++){bool same=true;for(int j=1;j<len;j++)if(s[pos+j]!=s[pos]){same=false;break;}if(same)continue;int count=1;while(pos+(count+1)*len<=n&&s.compare(pos,len,s,pos+count*len,len)==0)count++;if(count>=2&&(len*count>span||(len*count==span&&len<length))){length=len;times=count;span=len*count;}}if(span>0){start=pos;bestLen=length;bestCount=times;bestSpan=span;}}
    if(start<0){out+=runTechGuide(s.substr(cursor));break;}out+=runTechGuide(s.substr(cursor,start-cursor));string unit=s.substr(start,bestLen);for(char &c:unit)c=toupper(static_cast<unsigned char>(c));out+=unit+to_string(bestCount);cursor=start+bestSpan;}
    cout<<out<<'\n';}
int main(){solveTechGuide();}
```
