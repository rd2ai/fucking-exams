# 字母填写

## 题目

### 题目描述
一个01字符串，长度最大为200000。0代表蓝色，1代表红色。在每个格子上填一个小写字母，使得相同字母的颜色是相同的，希望最终出现次数最多的字母的出现次数最小。输出该小写字母组成的字符串（长度与01串相同）。

### 输入描述
一个01字符串s，长度最大为200000。0代表蓝色，1代表红色。
### 输出描述
一个小写字母组成的字符串，使得相同字母的颜色是相同的，希望最终出现次数最多的字母的出现次数最小，长度与01串相同。
### 样例
#### 输入

```text
01010101010101010101010101
```

#### 输出

```text
anbocpdqerfsgthuivjwkxlymz
```

## 题解

### 思路
同一个字母不能同时分给两种颜色，所以先把26个字母分成互不相交的两组。设0有a个、1有b个，为0分x种字母、为1分26-x种。

同色位置尽量均匀分配后，最高频次至少且恰好可以达到max(ceil(a/x),ceil(b/(26-x)))。枚举x=1到25，取这个最大值最小的划分；再给两种颜色各自轮流使用分到的字母，就能达到该下界。

如果只有一种颜色，直接轮流用全部26个字母。不要求每个字母都出现，输出任意最优方案即可。时间O(n+26)，空间O(n)，使用整数上取整避免浮点误差。

#### Python

```python
import sys
def solveTechGuide():
    s=sys.stdin.readline().strip();n=len(s);a=s.count('0');b=n-a
    if not a or not b:print(''.join(chr(97+i%26) for i in range(n)));return
    x=min(range(1,26),key=lambda z:max((a+z-1)//z,(b+25-z)//(26-z)));y=26-x;zero=one=0;out=[]
    for c in s:
        if c=='0':out.append(chr(97+zero%x));zero+=1
        else:out.append(chr(97+x+one%y));one+=1
    print(''.join(out))
if __name__=='__main__':solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){String s=new Scanner(System.in).next();int n=s.length(),a=0;for(char c:s.toCharArray())if(c=='0')a++;int b=n-a;char[]out=new char[n];if(a==0||b==0){for(int i=0;i<n;i++)out[i]=(char)('a'+i%26);}else{int best=Integer.MAX_VALUE,x=1;for(int z=1;z<26;z++){int value=Math.max((a+z-1)/z,(b+25-z)/(26-z));if(value<best){best=value;x=z;}}int y=26-x,zero=0,one=0;for(int i=0;i<n;i++)if(s.charAt(i)=='0')out[i]=(char)('a'+zero++%x);else out[i]=(char)('a'+x+one++%y);}System.out.println(new String(out));}
}
```
