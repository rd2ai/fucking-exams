# 二进制树

## 题目

### 题目描述
给出有n个节点的树，节点值为0或1，再给定l与r代表查询范围，寻找树里面有多少路径构成的二进制序列的值属于[l，r]内。
输入说明：第一行三个数分别为n,l,r,第二行为一个只包含0和1的字符串表示每个结点值，后面每行为节点的连接关系。

### 输入描述
第一行三个整数n，l，r，表示节点数，查询范围；第二行一个长度为n的字符串，表示每个节点的值；后面n-1行每行两个整数u,v，表示u,v之间存在一条边。
### 输出描述
一个整数，表示满足条件的路径数量。
### 样例
#### 输入

```text
4 4 5
1010
1 2
2 3
3 4
```
#### 输出

```text
3
```
#### 样例说明
1-2-3 值为5;  3-2-1值为5;  4-3-2-1值为5

### 规则与范围
1≤n≤2000，0≤l≤r≤10^18。统计至少包含两个节点的有向简单路径；正反方向分别计数，允许前导0。

## 题解

### 思路
树上两点间只有一条简单路径，枚举起点后向外遍历，每个到达的其他节点就唯一对应一条有向路径。沿路维护value，追加下一节点的位b时，变成2×value+b。

若value已经大于r，继续追加0或1也不会变小，可以剪枝。但前导0必须保留路径本身：不同端点、不同长度即使数值相同，也分别计数。正反方向也分别计数，单节点路径不计入。

每个起点最多访问n个节点，最坏时间O(n²)，空间O(n)。Java追加前先检查value≤(r-b)/2，避免先移位溢出；迭代记录父节点即可，不需要每条分支复制访问数组。

这个枚举版本适用于本题n≤2000的范围。

#### Python

```python
import sys
def solveTechGuide():
    tokens=iter(sys.stdin.buffer.read().split());n=int(next(tokens));low=int(next(tokens));high=int(next(tokens));bits=next(tokens).decode();g=[[] for _ in range(n)]
    for _ in range(n-1):
        u=int(next(tokens))-1;v=int(next(tokens))-1;g[u].append(v);g[v].append(u)
    ans=0
    for start in range(n):
        stack=[(start,-1,int(bits[start]))]
        while stack:
            u,parent,value=stack.pop()
            if value>high:continue
            if parent!=-1 and value>=low:ans+=1
            for v in g[u]:
                if v!=parent:
                    candidate=value*2+int(bits[v])
                    if candidate<=high:stack.append((v,u,candidate))
    print(ans)
if __name__=='__main__':solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){FastScanner in=new FastScanner();int n=in.nextInt();long low=in.nextLong(),high=in.nextLong();String bits=in.next();List<Integer>[]g=new ArrayList[n];for(int i=0;i<n;i++)g[i]=new ArrayList<>();for(int i=1;i<n;i++){int u=in.nextInt()-1,v=in.nextInt()-1;g[u].add(v);g[v].add(u);}long ans=0;for(int start=0;start<n;start++){ArrayDeque<long[]>stack=new ArrayDeque<>();stack.push(new long[]{start,-1,bits.charAt(start)-'0'});while(!stack.isEmpty()){long[]s=stack.pop();int u=(int)s[0],parent=(int)s[1];long value=s[2];if(value>high)continue;if(parent!=-1&&value>=low)ans++;for(int v:g[u])if(v!=parent){int b=bits.charAt(v)-'0';if(b<=high&&value<=(high-b)/2)stack.push(new long[]{v,u,value*2+b});}}}System.out.println(ans);}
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
