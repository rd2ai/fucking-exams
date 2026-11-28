# 第二大值池化

## 题目

### 题目描述
小哔在学习热门话题深度学习时，梦想早日毕业的小哔受常用的卷积神经网络(CNN)的池化操作启发，创建了自己的池化并应用于在图像处理中。

下面描述了应用小哔池化一次的过程，假设给定一个8* 8的矩阵。

1.将矩阵分成大小为2*2的子矩阵。
2.在每个2* 2的子矩阵中只留下第二大的数字。在这里，当子矩阵的四个元素为a4≤a3 ≤a2≤a1时，第二大数为元素a2。

3.重复2的过程，矩阵的大小不断缩小。现在小哔想知道当N * N矩阵通过重复应用池化操作，最终变成1 * 1时，留下的数是多少?

### 输入描述
第一行给出N，N是2的幂，2≤N≤1024。

接下来的N行，依次给出每行的N个元素。

矩阵的每个元素都是大于等于―10000且小于等于10000的整数。

2≤N≤ 1024

### 输出描述
输出最后剩余的数字。

### 样例
#### 输入

```
4
-6 -8 7 -4
-5 -5 14 11
11 11 -1 -1
4 9 -2 -4
```

#### 输出

```
11
```
#### 样例说明
当矩阵变成1*1时,留下的数是11

## 题解

### 思路
每轮把当前矩阵划为互不重叠的2×2块，四个数升序排列后取下标2，也就是第二大值，写到下一轮对应位置。相同数字按出现次数参与排序，如[5,5,1,0]第二大仍为5。

按行优先处理时，可以把结果覆盖写到原矩阵左上区域。写入位置总在已经读过的旧块之内，不会破坏后面还没处理的块；每轮只把有效边长减半。

必须逐层执行，结果并不等于原矩阵全体元素的第二大值。各轮处理单元数为N²+(N/2)²+…，总时间O(N²)，存储矩阵O(N²)，额外临时空间O(1)。

#### Python

```python
import sys
def solveTechGuide():
    it=iter(map(int,sys.stdin.buffer.read().split()));n=next(it);matrix=[[next(it) for _ in range(n)] for _ in range(n)];size=n
    while size>1:
        for r in range(0,size,2):
            for c in range(0,size,2):matrix[r//2][c//2]=sorted((matrix[r][c],matrix[r+1][c],matrix[r][c+1],matrix[r+1][c+1]))[2]
        size//=2
    print(matrix[0][0])
if __name__=='__main__':solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){FastScanner in=new FastScanner();int n=in.nextInt();int[][]matrix=new int[n][n];for(int i=0;i<n;i++)for(int j=0;j<n;j++)matrix[i][j]=in.nextInt();for(int size=n;size>1;size/=2)for(int r=0;r<size;r+=2)for(int c=0;c<size;c+=2){int[]values={matrix[r][c],matrix[r+1][c],matrix[r][c+1],matrix[r+1][c+1]};Arrays.sort(values);matrix[r/2][c/2]=values[2];}System.out.println(matrix[0][0]);}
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
