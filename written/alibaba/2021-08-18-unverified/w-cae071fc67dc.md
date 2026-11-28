# 求缺失的正方形顶点

## 题目

### 题目描述
给定一个正方形的三个不同顶点，求第四个顶点。正方形可以倾斜，不保证边与坐标轴平行。

### 整理后的接口
Java 实现 `public static int[] pair(int x1,int y1,int x2,int y2,int x3,int y3)`，输入及返回坐标按 int 接口表示。Python 版本输入三行，每行两个整数，输出第四点坐标。

### 整理样例
三个点为 (0,0)、(1,0)、(0,1)，第四点为 (1,1)。

## 题解

### 思路
三个顶点中，有一个点恰好连接正方形的两条相邻边。枚举这个点 A，另外两点为 B、C；当向量 AB·AC=0 时，两条边垂直，A 就是所需的直角顶点。

由平行四边形关系，第四点 D=B+C-A，分别计算横、纵坐标即可。不应只按横纵坐标去重，因为正方形可能旋转过。

时间、空间复杂度均为 O(1)。Java 点积使用 BigInteger，避免整型坐标差相乘溢出；返回坐标用精确转换，若不在 int 范围内会明确报错。Python 使用任意精度整数。

#### Java

```java
import java.math.BigInteger;
public class Solution {
    public static int[] pair(int x1,int y1,int x2,int y2,int x3,int y3){
        long[][] points={{x1,y1},{x2,y2},{x3,y3}};return missingTechGuide(points);
    }
    private static int[] missingTechGuide(long[][] p){
        for(int a=0;a<3;a++){int b=(a+1)%3,c=(a+2)%3;
            BigInteger ux=BigInteger.valueOf(p[b][0]-p[a][0]),uy=BigInteger.valueOf(p[b][1]-p[a][1]);
            BigInteger vx=BigInteger.valueOf(p[c][0]-p[a][0]),vy=BigInteger.valueOf(p[c][1]-p[a][1]);
            if(ux.multiply(vx).add(uy.multiply(vy)).signum()==0)return new int[]{Math.toIntExact(p[b][0]+p[c][0]-p[a][0]),Math.toIntExact(p[b][1]+p[c][1]-p[a][1])};
        }
        throw new IllegalArgumentException("Points do not form three square vertices");
    }
}
```

#### Python

```python
import sys

def solveTechGuide():
    data=list(map(int,sys.stdin.buffer.read().split()));points=[data[i:i+2] for i in range(0,6,2)]
    for a in range(3):
        b,c=(a+1)%3,(a+2)%3
        ux,uy=points[b][0]-points[a][0],points[b][1]-points[a][1]
        vx,vy=points[c][0]-points[a][0],points[c][1]-points[a][1]
        if ux*vx+uy*vy==0:
            print(points[b][0]+points[c][0]-points[a][0],points[b][1]+points[c][1]-points[a][1]);return

if __name__=='__main__':solveTechGuide()
```
