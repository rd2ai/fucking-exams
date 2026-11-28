# 最多把多少元素变成0

## 题目

### 题目描述
小美拿到了一个数组，她可以进行最多k次操作，每次操作任选一个元素加1或者减1。

小美希望最终0的数量尽可能多。你能帮帮她吗？

### 输入描述

第一行输入2个正整n,k，代表数组大小和小美的操作次数。
第二行输n个整ai，代表小美拿到的数组。
1<=n<=10^5
1<=k<=10^14
-10^9<=ai<=10^9

### 输出描述
一个整数，代表最终0的数量的最大值。

### 样例
#### 输入

```
4 5
-2 3 -2 9
```

#### 输出

```
2
```
#### 样例说明
对第二个元素操作3次减1，对第三个元素操作2次加1，这样数组变成[-2,0,0,9]。

请注意，方案并不是唯一的。但可以证明，0的数量不会超过2个。

## 题解

### 思路
把元素a变成0的最少操作数是|a|。每个归零元素都只贡献1个0，因此应优先选择代价最小的元素：对绝对值升序排序，依次扣除预算。

若某个代价已超过剩余预算，后面的代价只会更大，可以结束。贪心的依据是：选择任意t个元素的最小总成本，就是最小的t个绝对值之和；这个前缀也买不起时，不存在别的t个更便宜。

原本为0的元素代价为0，会自然计入。时间O(n log n)，空间O(n)；k最大10^14，Java必须用long。

#### Python

```python
def solveTechGuide():
    n, k = map(int, input().split())
    nums = sorted(map(abs, map(int, input().split())))

    count = 0
    for i in range(n):
        if k >= nums[i]:
            k -= nums[i]
            count += 1
        else:
            break

    print(count)
if __name__ == "__main__":
    solveTechGuide()
```

#### Java

```java
import java.util.Arrays;
import java.util.Scanner;

public class Main {
 public static void main(String[] args){solveTechGuide(args);}
    public static void solveTechGuide(String[] args) {
        Scanner scanner = new Scanner(System.in);
        int n = scanner.nextInt();
        long k = scanner.nextLong();
        int[] nums = new int[n];

        for (int i = 0; i < n; i++) {
            nums[i] = Math.abs(scanner.nextInt());
        }

        Arrays.sort(nums);

        int count = 0;
        for (int i = 0; i < n; i++) {
            if (k >= nums[i]) {
                k -= nums[i];
                count++;
            } else {
                break;
            }
        }

        System.out.println(count);
    }
}
```
