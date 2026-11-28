# 数字人生

## 题目

### 题目描述
给定长度为 n 的数字串 s，用宽度为 L 的七段数码管屏幕显示它。开始时所有灯管熄灭；第一天显示前 L 个数字，之后每天向右滑动一位，直到显示最后 L 个数字，此后保持不变。

一根灯管从亮变灭、或从灭变亮，都计一次变化。对所有 L=1～n，分别求从全灭到最终停留期间的变化总数，不计最终关闭屏幕。

使用常见七段数码管表示数字；例如 1 有2段亮、2有5段亮，1变成2需改变5段。

### 整理后的输入输出接口
输入一行数字串 s。输出 n 个整数，依次为屏幕宽度 1～n 的答案。

### 整理样例
输入：
```text
12
```
输出：
```text
7 7
```
说明：宽度1先点亮1的2段，再改变5段显示2；宽度2一次点亮1和2，共7段。

## 题解

### 思路
先把数字表示成七位掩码。数字 a 变成 b 的变化数，就是两个掩码异或后的 1 的数量；初次点亮的数量用数字亮段数的前缀和计算。

关键是统计每对相邻数字的变化被重复经历了几次。设第 i、i+1 个数字之间的变化数为 dᵢ，i 从 0 开始。当屏幕宽为 L 时，它被经历 min(i+1,n-1-i,L,n-L) 次：不能超过它左右的可用位置数，也不能超过屏幕宽度或滑动次数。

记 hᵢ=min(i+1,n-1-i)、m=min(L,n-L)，重复次数就变成 min(hᵢ,m)。按 h 分桶累加 d，再预处理两种前缀和：A[m]=Σ(h≤m)d，B[m]=Σ(h≤m)h×d。

于是所有滑动的总变化为 B[m]+m×(全部 d 之和-A[m])，再加上最初点亮前 L 个数字的数量。每个宽度 O(1) 求出，整体时间、空间复杂度均为 O(n)，计数使用 64 位整数。

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
    static void solveTechGuide(){
        String s=new Scanner(System.in).next();int n=s.length();
        int[] masks={0x3f,0x06,0x5b,0x4f,0x66,0x6d,0x7d,0x07,0x7f,0x6f};
        long[] prefix=new long[n+1],bucket=new long[n/2+1];
        for(int i=0;i<n;i++)prefix[i+1]=prefix[i]+Integer.bitCount(masks[s.charAt(i)-'0']);
        for(int i=0;i+1<n;i++){int h=Math.min(i+1,n-1-i);bucket[h]+=Integer.bitCount(masks[s.charAt(i)-'0']^masks[s.charAt(i+1)-'0']);}
        long[] a=new long[bucket.length],b=new long[bucket.length];
        for(int h=1;h<bucket.length;h++){a[h]=a[h-1]+bucket[h];b[h]=b[h-1]+h*bucket[h];}
        long total=a[a.length-1];StringBuilder out=new StringBuilder();
        for(int length=1;length<=n;length++){int m=Math.min(length,n-length);if(length>1)out.append(' ');out.append(prefix[length]+b[m]+m*(total-a[m]));}
        System.out.println(out);
    }
}
```

#### Python

```python
def solveTechGuide():
    s=input().strip();n=len(s)
    masks=[0x3f,0x06,0x5b,0x4f,0x66,0x6d,0x7d,0x07,0x7f,0x6f]
    ones=[bin(x).count('1') for x in range(128)]
    prefix=[0]
    for char in s:prefix.append(prefix[-1]+ones[masks[int(char)]])
    bucket=[0]*(n//2+1)
    for i in range(n-1):
        h=min(i+1,n-1-i)
        bucket[h]+=ones[masks[int(s[i])]^masks[int(s[i+1])]]
    a=[0]*len(bucket);b=[0]*len(bucket)
    for h in range(1,len(bucket)):
        a[h]=a[h-1]+bucket[h];b[h]=b[h-1]+h*bucket[h]
    total=a[-1];out=[]
    for length in range(1,n+1):
        m=min(length,n-length)
        out.append(str(prefix[length]+b[m]+m*(total-a[m])))
    print(' '.join(out))

if __name__=='__main__':solveTechGuide()
```

#### C++

```cpp
#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
int onesTechGuide(int x){int count=0;while(x){x&=x-1;count++;}return count;}
void solveTechGuide(){
    string s;cin>>s;int n=static_cast<int>(s.size());
    int masks[]={0x3f,0x06,0x5b,0x4f,0x66,0x6d,0x7d,0x07,0x7f,0x6f};
    vector<long long> prefix(n+1),bucket(n/2+1),a(n/2+1),b(n/2+1);
    for(int i=0;i<n;i++)prefix[i+1]=prefix[i]+onesTechGuide(masks[s[i]-'0']);
    for(int i=0;i+1<n;i++)bucket[min(i+1,n-1-i)]+=onesTechGuide(masks[s[i]-'0']^masks[s[i+1]-'0']);
    for(size_t h=1;h<bucket.size();h++){a[h]=a[h-1]+bucket[h];b[h]=b[h-1]+static_cast<long long>(h)*bucket[h];}
    long long total=a.back();
    for(int length=1;length<=n;length++){int m=min(length,n-length);if(length>1)cout<<' ';cout<<prefix[length]+b[m]+m*(total-a[m]);}
    cout<<'\n';
}
int main(){solveTechGuide();}
```
