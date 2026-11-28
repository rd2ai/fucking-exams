# 粉丝关注

## 题目

### 题目描述
小红是“小红书app”的忠实用户，他有n个账号，每个账号粉丝数为ai。

这天他又创建了一个新账号，他希望新账号的粉丝数恰好等于x。为此他可以向自己已有账号的粉丝们推荐自己的新账号，这样以来新账号就得到了之前粉丝的关注。

他想知道，他最少需要在几个旧账号发“推荐新账号”的文章，可以使得他的新账号粉丝数恰好为x，除此以外，他可以最多从中选择一个账号多次发“推荐新账号”的文章。

我们假设所有旧账号的粉丝们没有重叠，并且如果在第i个旧账号的粉丝们推荐了新账号，则新账号会直接涨粉 ai/2 下取整个，而如果小红选择在第 i个旧账号中多次推荐新账号，那么新账号就可以直接涨粉ai。

### 输入描述
输入包含2行。

第一行两个正整数 n, x(1 ≤ n, x ≤ 100)，分别表示小红的旧账号个数，和新账号想要的粉丝数。

第二行n个正整数 ai (1 ≤ ai ≤ 100)，表示小红每个旧账号的粉丝数。
### 输出描述
输出包含一行一个整数，表示小红最少需要向多少个旧帐号推荐新账号，如果无法做到，输出-1。
### 样例
#### 输入

```
5 8
1 2 3 4 10
```

#### 输出

```
2
```
#### 样例说明
选择第3个和第5个旧账号，并在第3个账号多次发文。

## 题解

### 思路
每个旧账号有三种选择：不推荐；只推荐一次增加floor(a_i/2)粉丝；使用唯一的多次推荐机会增加a_i粉丝。两种推荐方式都只算使用了1个旧账号，多次方式不能与普通方式在同一账号上叠加。

定义dp[sum][used]为当前考虑过的账号中，恰好获得sum粉丝、多次推荐机会是否使用时的最少账号数。每处理一个新账号，用上一层状态更新不选、普通、全量三种结果，超过x的状态忽略。

答案为两种used状态在sum=x处的较小值，不可达输出-1。每个账号只处理一次，所以用新数组承接，避免零增益或同账号被重复使用。时间O(nx)，滚动数组空间O(x)；Python保留等价记忆化搜索，空间O(nx)。

#### Python

```python
def solveTechGuide():
    def helper(i, x, extra):
        if x == 0:
            return 0
        if i >= n:
            return n + 1
        if memo[i][x][extra] != -1:
            return memo[i][x][extra]

        no = helper(i + 1, x, extra)
        one = n + 1
        if x >= fans[i] // 2:
            one = helper(i + 1, x - fans[i] // 2, extra) + 1

        multi = n + 1
        if x >= fans[i] and not extra:
            multi = helper(i + 1, x - fans[i], True) + 1

        memo[i][x][extra] = min(no, one, multi)
        return memo[i][x][extra]

    n, x = map(int, input().split())
    fans = list(map(int, input().split()))
    memo = [[[-1] * 2 for _ in range(105)] for _ in range(105)]

    result = helper(0, x, False)
    if result == n + 1:
        print(-1)
    else:
        print(result)
if __name__ == "__main__":
    solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){FastScanner in=new FastScanner();int n=in.nextInt(),target=in.nextInt(),inf=n+1;int[][]dp=new int[target+1][2];for(int[]row:dp)Arrays.fill(row,inf);dp[0][0]=0;for(int i=0;i<n;i++){int full=in.nextInt(),half=full/2;int[][]next=new int[target+1][2];for(int sum=0;sum<=target;sum++)next[sum]=dp[sum].clone();for(int sum=0;sum<=target;sum++)for(int used=0;used<2;used++)if(dp[sum][used]<inf){if(sum+half<=target)next[sum+half][used]=Math.min(next[sum+half][used],dp[sum][used]+1);if(used==0&&sum+full<=target)next[sum+full][1]=Math.min(next[sum+full][1],dp[sum][0]+1);}dp=next;}int answer=Math.min(dp[target][0],dp[target][1]);System.out.println(answer>=inf?-1:answer);}
    static class FastScanner {
        private final java.io.InputStream in = System.in;
        private final byte[] buffer = new byte[1 << 16];
        private int pos, size;
        private int read() {
            if (pos >= size) {
                try { size = in.read(buffer); pos = 0; }
                catch (java.io.IOException e) { throw new java.io.UncheckedIOException(e); }
                if (size < 0) return -1;
            }
            return buffer[pos++];
        }
        String next() {
            StringBuilder s = new StringBuilder();
            int c; do { c = read(); } while (c >= 0 && c <= 32);
            while (c > 32) { s.append((char)c); c = read(); }
            return s.toString();
        }
        int nextInt() { return Integer.parseInt(next()); }
        long nextLong() { return Long.parseLong(next()); }
    }

}
```
