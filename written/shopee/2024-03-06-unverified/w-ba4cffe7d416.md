# 拼电话号码游戏

## 题目

### 题目描述
幼儿园老师与小朋友做游戏，老师准备一个电话号码，幼儿从一叠识字卡片(每张卡片上有0~ 9、  A~Z、a ~z中的一个字母)中抽出任意(大于零)张卡片，顺序展示，然后进行如下操作：

选择任意连续的若工张卡片，并将这些卡片按从小到大顺序排列任意多次操作后，若所有卡片组成的字符串与老师展示的电话号码完全相同，则该幼儿游戏成功，输出1。否则失败，输出0，若有字母，返回-1

给出电话号码，及N个幼儿选择的卡片序列，预测此轮游戏的结果 。

提示:
1、卡片总数足够多，且每个字母的卡片数足够多 。
2、电话号码只包含数字，长度最少为3，最大为11。

操作只能把连续片段升序排列，不能任意交换或删除。输入使用方法sortSubStringToBuildPhoneNum(phoneNum,cardListArray)，返回与候选数组等长的结果数组；候选含任意字母时返回-1，即使长度也不匹配。

## 题解

### 思路
升序排列一个连续片段，本质上只能让较小数字向左越过较大数字，不能让较大数字越过左边更小的数字。仅比较数字频次相同并不足以保证可转换。

为源串的每种数字保存位置队列。从左到右读取目标号码的数字d，取源串中还未使用的最早d，位置为p。若任意更小数字的队首位置在p之前，它会挡住d，排序无法把d提到当前目标位置，立即失败；否则取走这个d。

若没有更小数字阻挡，可以通过对相邻逆序对排序逐步把d移到前面，且不会改变其他未取数字的相对顺序，因此这一检查也充分。逐位处理即可。

候选中含字母优先返回-1，长度或频次不足返回0，否则成功为1。单个候选时间O(10L)，空间O(L)，保留题目给定方法入口。

#### Java

```java
import java.util.*;
public class Solution {
 public int[] sortSubStringToBuildPhoneNum(String phoneNum,String[]cardListArray){int[]result=new int[cardListArray.length];for(int i=0;i<result.length;i++)result[i]=checkTechGuide(phoneNum,cardListArray[i]);return result;}
 private int checkTechGuide(String phone,String cards){for(char c:cards.toCharArray())if(c<'0'||c>'9')return -1;if(phone.length()!=cards.length())return 0;ArrayDeque<Integer>[]positions=new ArrayDeque[10];for(int d=0;d<10;d++)positions[d]=new ArrayDeque<>();for(int i=0;i<cards.length();i++)positions[cards.charAt(i)-'0'].add(i);for(char c:phone.toCharArray()){int d=c-'0';if(positions[d].isEmpty())return 0;int p=positions[d].peek();for(int smaller=0;smaller<d;smaller++)if(!positions[smaller].isEmpty()&&positions[smaller].peek()<p)return 0;positions[d].remove();}return 1;}
}
```

#### C++

```cpp
#include <bits/stdc++.h>
using namespace std;
class Solution {
 int checkTechGuide(const string&phone,const string&cards){for(char c:cards)if(c<'0'||c>'9')return -1;if(phone.size()!=cards.size())return 0;queue<int>positions[10];for(int i=0;i<(int)cards.size();i++)positions[cards[i]-'0'].push(i);for(char c:phone){int d=c-'0';if(positions[d].empty())return 0;int p=positions[d].front();for(int smaller=0;smaller<d;smaller++)if(!positions[smaller].empty()&&positions[smaller].front()<p)return 0;positions[d].pop();}return 1;}
public:vector<int>sortSubStringToBuildPhoneNum(string phoneNum,vector<string>&cardListArray){vector<int>result;for(const string&s:cardListArray)result.push_back(checkTechGuide(phoneNum,s));return result;}
};
```
