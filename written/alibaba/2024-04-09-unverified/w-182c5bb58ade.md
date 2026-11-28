# 按下标二进制奇偶转换大小写

## 题目

### 题目描述
小淘拿到了一个仅包含小写字母的字符串s
对于每个下标p，如果p的二进制表示有奇数个1，那么将sp修改为对应的大写字母（下标从1开始）
例如字符串abcdefg其中下标1 2 4 7在二进制下都有奇数个1，因此字符串变成ABcDefG

输入一行非空小写字符串，长度不超过200000，输出转换后的字符串。

## 题解

### 思路
字符位置从1开始，字符串访问从0开始，先把这两个下标对应好。位置p的二进制1的数量为奇数，就把第p个字符转为大写。

Python用parity[p]=parity[p>>1] XOR (p&1)递推奇偶性：右移后的高位与最低位合起来，正好是p的全部二进制位。Java直接使用Integer.bitCount，无需处理二进制字符串。

按原顺序拼接结果。样例中位置1、2、4、7满足条件。Python时间O(n)、空间O(n)；Java对固定32位整数计数，每个位置O(1)，总时间O(n)，输出空间O(n)。

#### Python

```python
import sys
def solveTechGuide():
    s=sys.stdin.readline().strip();parity=[0]*(len(s)+1);out=[]
    for i,c in enumerate(s,1):
        parity[i]=parity[i>>1]^(i&1)
        out.append(c.upper() if parity[i] else c)
    print(''.join(out))
if __name__ == "__main__":
    solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){Scanner in=new Scanner(System.in);String s=in.next();StringBuilder out=new StringBuilder();for(int i=0;i<s.length();i++)out.append((Integer.bitCount(i+1)&1)==1?Character.toUpperCase(s.charAt(i)):s.charAt(i));System.out.println(out);}
}
```
