# 小美的解释器

## 题目

### 题目描述

小美因为自己差劲的表达能力而苦恼，小美想制作一个解释器，这样她可以在无法表达的情况下让解释器帮她解释。好巧不巧小美翻开了编译原理的书，找到了解释器的制作方式，她决定先制作一个书上习题中描述的小小解释器试试。

小美需要读入一行字符串，其格式为"key1=val1; key2=val2;  ...; keyn-1=valn-1; keyn=valn;"(不包含引号)这样的n对key,value对，其中keyi和vali为第 i 对key,value对，且均为仅包含大小写英文字母、数字与斜杠的非空字符串。例如对于字符串"SHELL=/bin/bash;HOME=/home/xiaomei;LOGNAME=xiaomei;"，那么其中包含三对key,value对，以(key,value)形式展示，分别为(SHELL,/bin/bash)、(HOME,/home/xiaomei)、(LOGNAME,xiaomei)。

接下来，小美的解释器需要接受q次询问，每次询问给出一个仅包含大小写英文字母、数字与斜杠的非空字符串，如果存在某对key,value对的key值与之相同，那么输出对应的value；如果存在多对key,value对的key值与之相同，那么输出其中编号最大的，也即最后那一对的value值；如果一对也不存在，那么输出EMPTY。

### 输入描述

第一行一个字符串S，满足题中所述格式。

接下来一个整数q，表示有q个询问。

接下来q行，每行一个仅包含大小写英文字母、数字与斜杠的非空字符串，分别为S1,S2,...,Sq，依次表示q次询问。

令|S|表示字符串S的长度。

S中至少包含一对key,value对。

### 输出描述

输出q行，每行一个字符串表示答案。

### 样例输入
```text
LOGNAME=default;SHELL=/bin/bash;HOME=/home/xiaomei;LOGNAME=xiaomei;
4
SHELL
HOME
LOGNAME
logname
```
### 样例输出
```text
/bin/bash
/home/xiaomei
xiaomei
EMPTY
```

### 样例说明

第3个询问有两对满足，分别是第1对和第4对，选择编号大的（也就是后者），为xiaomei而不是default。

第4个询问不存在满足的，输出EMPTY。

## 题解

### 思路
先按分号拆出每一对赋值，再按等号拆成key与value，按原顺序写入哈希表。同一个key再次出现时直接覆盖旧值，自然留下最后一次赋值。

之后每次询问直接查表，存在就输出value，否则输出EMPTY。key大小写敏感，不能统一转小写。读取赋值串时要读完整一行，避免分号后有空格时只读到第一项；末尾分号产生的空项跳过即可。

设输入和询问总字符数为L，哈希表期望时间O(L)，空间为所有最终键值的总长度。

#### Python

```python
import re

def solveTechGuide():
    s = input().rstrip(";")
    s = re.sub(r";", " ", s)
    mp = {}

    for item in s.split():
        key, value = item.split("=")
        mp[key] = value

    q = int(input())
    for i in range(q):
        key = input().rstrip()
        if key in mp:
            print(mp[key])
        else:
            print("EMPTY")

if __name__ == '__main__':
    t = 1
    # t = int(input())
    for i in range(t):
        solveTechGuide()
```

#### Java

```java
import java.io.*;
import java.util.*;
public class Main {
 public static void main(String[] args)throws Exception{solveTechGuide();}
 static void solveTechGuide()throws Exception{BufferedReader in=new BufferedReader(new InputStreamReader(System.in));String s=in.readLine();Map<String,String> map=new HashMap<>();for(String part:s.split(";")){part=part.trim();if(part.isEmpty())continue;int equal=part.indexOf('=');map.put(part.substring(0,equal),part.substring(equal+1));}int q=Integer.parseInt(in.readLine().trim());StringBuilder out=new StringBuilder();while(q-->0){String key=in.readLine().trim();out.append(map.getOrDefault(key,"EMPTY")).append('\n');}System.out.print(out);}
}
```
