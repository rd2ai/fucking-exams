# 好元素

## 题目

### 题目描述
游游定义一个排列中，满足以下条件的元素为”好元素“：对于第i个元素ai 而言，ai 是前i个元素的最大值。例如，[3,1,5,2,4]，第一个和第三个元素是好元素。

游游希望你构建一个长度为n的排列，其中有k个好元素，且任意两个好元素不相邻。你能帮帮她吗？

排列的定义：由1到n的所有正整数组成的长度为n的数组，每个正整数正好出现一次。

### 输入描述
两个正整数n，k，用空格隔开。
1<=n<=105
1<=k<=[n//2]
### 输出描述
一行n个正整数，代表游游构造的排列。有多解的时候输出任意即可。

### 样例
#### 输入

```text
5 2

```
#### 输出

```text
3 1 5 2 4
```

## 题解

### 思路
好元素就是从左向右出现的新最大值，第一个位置一定是好元素。把最大的k个数n-k+1到n依次放在位置1、3、…、2k-1，让它们逐次刷新最大值。

相邻两个好元素之间放一个较小的数，剩余较小的数全部放在最后。由于这些数都小于第一个好元素，不会产生新的好元素。因此好元素恰有k个，且任意两个都不相邻。

k≤floor(n/2)保证位置足够。每个1到n的数恰好用一次，时间O(n)，输出空间O(n)。

#### Python

```python
import sys
def solveTechGuide():
    n,k=map(int,sys.stdin.buffer.read().split());ans=[]
    for i in range(k):
        ans.append(n-k+1+i)
        if i<k-1:ans.append(i+1)
    ans.extend(range(k,n-k+1));print(*ans)
if __name__=='__main__':solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){Scanner in=new Scanner(System.in);int n=in.nextInt(),k=in.nextInt();StringJoiner out=new StringJoiner(" ");for(int i=0;i<k;i++){out.add(String.valueOf(n-k+1+i));if(i<k-1)out.add(String.valueOf(i+1));}for(int i=k;i<=n-k;i++)out.add(String.valueOf(i));System.out.println(out);}
}
```
