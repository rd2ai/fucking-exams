# 满二叉搜索树的查找路径

## 题目

### 题目描述
给定2^n-1个不同的整数(1<=n<=10,n为整数),构建一棵平衡满二叉搜索树

二叉搜索树定义如下:

1)节点的左子树只包含小于当前节点的数。

2)节点的右子树只包含大于当前节点的数。

3)所有左子树和右子树自身必须也是二叉搜索树。例7个数字1234567构建的满二叉搜索树如下所示

```bash
 4
  2   6
1  3 5  7
```

再给一个待查找数,计算查找路径和结果。

### 输入描述
输入分2行, 第一行为2^n-1个未排序的整数，空格分隔,用于构建二叉搜索树,其中1<=n<=10

第二行为待查找的整数。

所有输入整数的取值范围为[-32768，32767]。
### 输出描述

搜索的路径和结果 路径从根节点开始,用S表示,查找左树用L表示，查找右树使用R表示，找到后使用Y表示，最终未找到使用N表示。

### 样例
#### 输入

```
2 1 3 7 5 6 4
6
```

#### 输出

```
SRY
```
#### 样例说明
从根节点开始，所以路径的第一部分为S，待查找数为6，大于4，所以要查找右树，路径增加R,正好找到。所以最后增加Y,最终输出SRY

路径中的L/R只表示实际进入存在的子节点；叶子不匹配时直接追加N，不记录走向空节点。

## 题解

### 思路
不同整数排序后，中间值一定是平衡满二叉搜索树的根；左右两半又分别是左右子树。因此无需实际建树，直接二分即可得到同样的查找路径。

开始记S。若命中当前中点，加Y并结束；否则根据大小进入仍然存在的左子树或右子树，分别记L或R。到叶子仍未命中时直接记N，不再记录走向空孩子的方向。

数组长度为2^h−1，当前层数为depth时，若2^depth>数组长度，当前节点已经是叶子。这是实现里提前停止的依据。样例先比较根4，再进入右子树命中6，输出SRY。排序O(k log k)，查找O(log k)，空间O(k)。

#### Python

```python
def solveTechGuide():
    numbers = list(map(int, input().split()))
    target = int(input())
    numbers.sort()
    result = "S"
    left, right = 0, len(numbers) - 1
    depth = 0
    while left <= right:
        mid = (left + right) // 2
        depth += 1
        if numbers[mid] == target:
            result += "Y"
            break
        if numbers[mid] > target:
            if (1 << depth) > len(numbers): break
            result += "L"
            right = mid - 1
        else:
            if (1 << depth) > len(numbers): break
            result += "R"
            left = mid + 1
    if result[-1] != 'Y': result += "N"
    print(result)
if __name__ == "__main__":
    solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
 public static void main(String[] args){solveTechGuide(args);}

    public static void solveTechGuide(String[] args) {
        Scanner scanner = new Scanner(System.in);
        List<Integer> numbers = new ArrayList<>();
        String[] tokens = scanner.nextLine().trim().split("\\s+");
        for (String token : tokens) {
            numbers.add(Integer.parseInt(token));
        }
        int target = scanner.nextInt();
        Collections.sort(numbers);
        String result = "S";
        int left = 0, right = numbers.size() - 1;
        int depth = 0;
        while (left <= right) {
            int mid = (left + right) / 2;
            depth++;
            if (numbers.get(mid) == target) {
                result += "Y";
                break;
            }
            if (numbers.get(mid) > target) {
                if ((1 << (depth)) > numbers.size()) break;
                result += "L";
                right = mid - 1;
            } else {
                if ((1 << (depth)) > numbers.size()) break;
                result += "R";
                left = mid + 1;
            }
        }
        if (result.charAt(result.length() - 1) != 'Y') result += "N";
        System.out.println(result);
    }
}
```
