# 红色元素的最少交换

## 题目

### 题目描述
小美拿到了一个排列，其中初始所有元素都是红色，但有一些元素被染成了白色。

小美每次操作可以选择交换任意两个红色元素的位置。她希望操作尽可能少的次数使得数组变成非降序，你能帮帮她吗？

排列是指：一个长度为n的数组，其中 1 到n每个元素恰好出现了一次。

### 输入描述
第一行输入一个正整数n，代表数组的长度。

第二行输入n个正整数ai，代表数组的元素。

第三行输入一个长度为n的字符串，代表数组元素的染色情况。第i个字符为'R'代表第i个元素被染成红色，为'W'代表初始的白色。
### 输出描述
如果无法完成排序，请输出 -1。否则输出一个整数，代表操作的最小次数。

### 样例
#### 输入

```
4
1 3 2 4
WRRW
```

#### 输出

```
1
```
#### 样例说明
第一次操作，交换 2 和 3，数组变成[1,2,3,4]

1≤n≤200000。白色元素不能移动；交换只在两个红色元素之间进行，红色属性随元素保留。

## 题解

### 思路
白色元素完全不能参与交换，因此它必须一开始就在最终位置，即a[i]=i，否则无解。所有白色固定正确后，其余红色位置上的数字也必然只对应红色位置。

把位置i连到数字a[i]的目标位置，排列分解成若干环。长度L的环，用任意交换至少需要L-1次，也可以让一个位置依次与环内其他位置交换恰好L-1次完成。

迭代沿环走到已访问位置，累加每个红色环的长度减1。长度1代表已经正确，贡献0。不必真的构建每个点只有一个出口的邻接表。

时间O(n)，空间O(n)，避免长环递归溢出。

#### Python

```python
import sys
def solveTechGuide():
    tokens=iter(sys.stdin.buffer.read().split());n=int(next(tokens));a=[int(next(tokens))-1 for _ in range(n)];color=next(tokens).decode()
    if any(color[i]=='W' and a[i]!=i for i in range(n)):print(-1);return
    seen=bytearray(n);answer=0
    for start in range(n):
        if color[start]!='R' or seen[start]:continue
        u=start;length=0
        while not seen[u]:seen[u]=1;length+=1;u=a[u]
        answer+=length-1
    print(answer)
if __name__=='__main__':solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){FastScanner in=new FastScanner();int n=in.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=in.nextInt()-1;String color=in.next();for(int i=0;i<n;i++)if(color.charAt(i)=='W'&&a[i]!=i){System.out.println(-1);return;}boolean[]seen=new boolean[n];int answer=0;for(int start=0;start<n;start++)if(color.charAt(start)=='R'&&!seen[start]){int u=start,length=0;while(!seen[u]){seen[u]=true;length++;u=a[u];}answer+=length-1;}System.out.println(answer);}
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
