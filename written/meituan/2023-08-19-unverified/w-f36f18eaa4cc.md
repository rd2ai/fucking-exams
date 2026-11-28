# 01串翻转权值之和

## 题目

### 题目描述
小美定义一个 01 串的权值为：每次操作选择一位取反，使得相邻字符都不相等的最小操作次数。

例如，"10001"的权值是 1，因为只需要修改一次：对第三个字符取反即可。

现在小美拿到了一个 01 串，她希望你求出所有非空连续子串的权值之和，你能帮帮她吗？

### 输入描述
一个仅包含'0'和'1'的字符串，长度不超过 2000。
### 输出描述
所有非空子串的权值和。
### 样例
#### 输入

```text
10001
```

#### 输出

```text
8
```
#### 样例说明
长度为 2 的子串中，有 2 个"00"的权值是 1。

长度为 3 的 3 个子串权值都是 1。

长度为 4 的 2 个子串权值都是 1。

长度为 5 的 1 个子串权值是 1。

总权值之和为 2+3+2+1=8

## 题解

### 思路
任意一段字符串，要让相邻字符都不同，最终只能是0101…或1010…两种交替模式。预先用原串与全局模式0101…比较，记录不匹配次数的前缀和。

对子串[l,r)，它与这个模式在对应位置上的不匹配数为d，与另一个互补模式的不匹配数就是长度-d。因此权值为min(d,长度-d)。子串起点奇偶不同，只会交换两种模式，不影响取最小值。

枚举所有非空子串，每次用前缀和O(1)取得d并累加。长度1自然贡献0。时间O(n²)，空间O(n)，总答案用64位。

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){String s=new Scanner(System.in).next();int n=s.length();int[]prefix=new int[n+1];for(int i=0;i<n;i++)prefix[i+1]=prefix[i]+(s.charAt(i)-'0'!=(i&1)?1:0);long ans=0;for(int l=0;l<n;l++)for(int r=l+1;r<=n;r++){int mismatch=prefix[r]-prefix[l];ans+=Math.min(mismatch,r-l-mismatch);}System.out.println(ans);}
}
```

#### C++

```cpp
#include <bits/stdc++.h>
using namespace std;
int solveTechGuide(){string s;cin>>s;int n=s.size();vector<int>prefix(n+1);for(int i=0;i<n;i++)prefix[i+1]=prefix[i]+((s[i]-'0')!=(i&1));long long ans=0;for(int l=0;l<n;l++)for(int r=l+1;r<=n;r++){int mismatch=prefix[r]-prefix[l];ans+=min(mismatch,r-l-mismatch);}cout<<ans<<"\n";return 0;}
int main(){return solveTechGuide();}
```
