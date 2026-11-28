# 游游的整数对

## 题目

### 题目描述
游游拿到了一个正整数 n，她希望找到一对正整数 x, y 满足 |x!*y - y - n| 最小，且 x,y 都不等于2，感叹号表示阶乘。你能帮帮她吗？

1 <= n <= 1e9

### 输入描述
输入为一个正整数n，1 <= n <= 1e9；

### 输出描述
输出为两个正整数x，y，x 和 y 都不等于 2。

### 样例
#### 输入

```text
44
```

#### 输出

```text
3 9
```

## 题解

### 思路
把目标写成|(x!-1)y-n|。固定x后，令d=x!-1，距离n最近的d的倍数只可能在n/d两侧，因此优先检查floor(n/d)和它加1。

y必须是正整数且不能等于2。若最近候选被排除，还需检查1和3，它们分别是被禁止值2两侧最近的合法值。x=1时表达式恒为n，可先把(1,1)作为基准答案。

x!增长很快。一旦d>2n，任意合法y≥1都有dy-n>n，不可能优于基准；后续阶乘更大，也无需枚举。因此只需少量阶乘，x跳过2，所有算术用64位。

有多个最优答案时输出任意一组。枚举次数为首次超过2n的阶乘下标，额外空间O(1)。

#### Python

```python
import sys
def solveTechGuide():
    n=int(sys.stdin.readline());best=n;answer=(1,1);fact=1
    for x in range(2,21):
        fact*=x
        if x==2:continue
        d=fact-1;base=n//d
        for y in {1,3,base,base+1}:
            if y<1 or y==2:continue
            diff=abs(d*y-n)
            if diff<best:best=diff;answer=(x,y)
        if d>2*n:break
    print(*answer)
if __name__=='__main__':solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){long n=new Scanner(System.in).nextLong(),best=n,fact=1,ansY=1;int ansX=1;for(int x=2;x<=20;x++){fact*=x;if(x==2)continue;long d=fact-1,base=n/d;long[] candidates={1,3,base,base+1};for(long y:candidates){if(y<1||y==2)continue;long diff=Math.abs(d*y-n);if(diff<best){best=diff;ansX=x;ansY=y;}}if(d>2*n)break;}System.out.println(ansX+" "+ansY);}
}
```
