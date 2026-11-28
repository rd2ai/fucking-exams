# 整数乘法分解

## 题目

### 题目描述
给你一个整数N(1 < N < 256)，它的一个分解是N = a1 x a2 x a3 x...x ax,其中1 <ai ≤ aj(i≤ j)

对于整数N,请依次输出每一个分解(按照字典序)

例如,给定整数24,输出是

```
24=2*2*2*3
24=2*2*6
24=2*3*4
24=2*12
24=3*8
24=4*6
24=24
```

### 输入描述
输入只有一个整数N
### 输出描述
按照字典序，依次输出整数N的每一个分解.

### 样例
#### 输入

```
11
```

#### 输出

```
11=11
```

## 题解

### 思路
递归状态为还需分解的剩余乘积n与下一因子的最小值p。从p开始升序枚举能整除n的因子i，选择后递归分解n/i，下一最小因子仍为i，从而允许重复因子但禁止下降。

剩余乘积为1时，当前因子链就是一个完整方案。每种非递减分解只有一条生成路径，不会因交换因子而重复。因子按数值升序枚举，输出自然满足数值序列的字典序，不是对整行字符串排序。

允许只取原整数本身，素数只有这一种分解。输入N<256，枚举规模很小；复杂度按生成的搜索状态与输出总长度计算，递归深度至多log₂N。打印等号左边时始终使用原N，不能使用已递归到1的剩余值。

#### Java

```java
import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public class Main {
 public static void main(String[] args){solveTechGuide(args);}
    public static void solveTechGuide(String[] args) {
        Scanner scanner = new Scanner(System.in);
        int n = scanner.nextInt();
        List<List<Integer>> ans = factorTechGuide(n, 2);
        for (List<Integer> v : ans) {
            System.out.print(n + "=");
            for (int i = 0; i < v.size(); i++) {
                System.out.print(v.get(i));
                if (i < v.size() - 1) {
                    System.out.print("*");
                }
            }
            System.out.println();
        }
    }

    private static List<List<Integer>> factorTechGuide(int n, int p) {
        List<List<Integer>> result = new ArrayList<>();
        if (n == 1) {
            result.add(new ArrayList<>());
            return result;
        }
        for (int i = p; i <= n; i++) {
            if (n % i == 0) {
                for (List<Integer> v : factorTechGuide(n / i, i)) {
                    List<Integer> temp = new ArrayList<>();
                    temp.add(i);
                    temp.addAll(v);
                    result.add(temp);
                }
            }
        }
        return result;
    }
}
```

#### C++

```cpp
#include <iostream>
#include <vector>

using namespace std;

int originalTechGuide;
void printResult(int n, vector<int>& vec) {
    cout << originalTechGuide << "=";
    for (int i = 0; i < vec.size(); i++) {
        cout << vec[i];
        if (i < vec.size() - 1) {
            cout << "*";
        }
    }
    cout << endl;
}

void factorTechGuide(int n, int p, vector<int>& temp) {
    if (n == 1) {
        printResult(n, temp);
        return;
    }
    for (int i = p; i <= n; i++) {
        if (n % i == 0) {
            temp.push_back(i);
            factorTechGuide(n / i, i, temp);
            temp.pop_back();
        }
    }
}

int solveTechGuide() {
    int n;
    cin >> n;
    originalTechGuide = n;
    vector<int> temp;
    factorTechGuide(n, 2, temp);
    return 0;
}

int main(){return solveTechGuide();}
```
