# 内聚值最大的微服务环

## 题目

### 题目描述
开发团队为了调研微服务调用情况,对n个微服务调用数据进行了采集分析,微服务使用数字0至n-1进行编号，给你一个下标从0开始的数组edges , 其中edges[i]表示存在一条从微服务i到微服务edges[i]的接口调用。

我们将形成1个环的多个微服务称为微服务群组，一个微服务群组的所有微服务数量为L，能够访问到该微服务群组的微服务数量为V,这个微服务群组的内聚值H=L-V.

已知提供的数据中有1个或多个微服务群组，请按照内聚值H的结果从大到小的顺序对所有微服务群组(（H相等时，取环中最大的数进行比较)排序，输出排在第一的做服务群组，输出时每个微服务群组输出的起始编号为环中最小的数。

### 输入描述

入参分为两行输入: 第一行为n,表示有n个微服务 第二行为数组edges,其中edges[i]表示存在一条从微服务i到微服务edges[i]的接口调用，数字以空格分隔。

输入范围说明: n== edges.length 2<= n <=10^5 0  <= edges[i] <= n-1

edges[i] !=i

### 输出描述

输出排在第一的微服务群组的编号数组，按照环的访问顺序输出，起始编号为环中最小的数,数字以空格分隔。

### 样例
#### 输入

```
4
3 3 0 2
```

#### 输出

```
0 3 2
```
#### 样例说明
0→3→2→0形成环，L=3。只有环外节点1能到达这个环，V=1，因此H=2。从最小编号0开始沿调用方向输出0 3 2。

V只统计能沿调用边到达该环的环外节点，不包含环内节点。H相同时，环内最大编号更大者优先。

## 题解

### 思路
每个节点恰有一条出边，环外节点最终都会流入某个环。先拓扑剥离所有入度为0的节点，剩余节点恰好是各个环。

维护count[v]为已剥离并汇入v的环外节点数。弹出u时，执行count[edges[u]]+=count[u]+1，再减少后继入度。这样从叶子到环逐步汇总，既不会把环内节点算入V，也不会重复统计分支。

随后沿出边逐个遍历剩下的环，环长度就是L，环上count之和就是V，得到H=L−V。选H最大、同分时环内最大编号最大的环。把它旋转到最小编号开头，沿出边输出，不能按编号排序打乱环方向。

拓扑剥离和环遍历都是O(n)；保留实现对各环排序，总时间O(n+k log k)，空间O(n)，k为环数。

#### Python

```python
from collections import deque

def solveTechGuide():
    n = int(input()) # number of microservices
    edges = list(map(int, input().split()))
    in_degree = [0] * n
    service_count = [0] * n

    for edge in edges:
        in_degree[edge] += 1

    queue = deque()
    for i in range(n):
        if in_degree[i] == 0:
            queue.append(i)

    while queue:
        size = len(queue)
        while size > 0:
            current = queue.popleft()
            in_degree[edges[current]] -= 1
            service_count[edges[current]] += service_count[current] + 1
            if in_degree[edges[current]] == 0:
                queue.append(edges[current])
            size -= 1

    groups = []
    cohesion_values = []
    max_numbers = []

    for i in range(n):
        if in_degree[i] == 0:
            continue
        current = i
        cohesion = 0
        max_number = i
        group = []
        while in_degree[current] > 0:
            cohesion += service_count[current]
            group.append(current)
            in_degree[current] = 0
            current = edges[current]
            max_number = max(max_number, current)
        groups.append(group)
        max_numbers.append(max_number)
        cohesion_values.append(len(group) - cohesion)

    indices = list(range(len(cohesion_values)))
    indices.sort(key=lambda x: (-cohesion_values[x], -max_numbers[x]))

    result = []
    group_to_output = groups[indices[0]]

    start = min(group_to_output)
    for node in group_to_output:
        result.append(start)
        start = edges[start]

    print(" ".join(map(str, result)))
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
        int n = scanner.nextInt(); // number of microservices
        int[] edges = new int[n];
        int[] inDegree = new int[n];
        int[] serviceCount = new int[n];

        for (int i = 0; i < n; ++i) {
            edges[i] = scanner.nextInt();
            inDegree[edges[i]]++;
        }

        Queue<Integer> queue = new LinkedList<>();
        for (int i = 0; i < n; ++i) {
            if (inDegree[i] == 0) {
                queue.add(i);
            }
        }

        while (!queue.isEmpty()) {
            int size = queue.size();
            while (size-- > 0) {
                int current = queue.poll();
                inDegree[edges[current]]--;
                serviceCount[edges[current]] += serviceCount[current] + 1;
                if (inDegree[edges[current]] == 0) {
                    queue.add(edges[current]);
                }
            }
        }

        List<List<Integer>> groups = new ArrayList<>();
        List<Integer> cohesionValues = new ArrayList<>();
        List<Integer> maxNumbers = new ArrayList<>();

        for (int i = 0; i < n; ++i) {
            if (inDegree[i] == 0) continue;
            int current = i;
            int cohesion = 0;
            int maxNumber = i;
            List<Integer> group = new ArrayList<>();
            while (inDegree[current] > 0) {
                cohesion += serviceCount[current];
                group.add(current);
                inDegree[current] = 0;
                current = edges[current];
                maxNumber = Math.max(maxNumber, current);
            }
            groups.add(group);
            maxNumbers.add(maxNumber);
            cohesionValues.add(group.size() - cohesion);
        }

        List<Integer> indices = new ArrayList<>();
        for (int i = 0; i < cohesionValues.size(); ++i) {
            indices.add(i);
        }

        indices.sort(new Comparator<Integer>() {
            @Override
            public int compare(Integer a, Integer b) {
                int c=Integer.compare(cohesionValues.get(b),cohesionValues.get(a));
                return c!=0?c:Integer.compare(maxNumbers.get(b),maxNumbers.get(a));
            }
        });

        List<Integer> result = new ArrayList<>();
        List<Integer> groupToOutput = groups.get(indices.get(0));

        int start = Collections.min(groupToOutput);
        for (int i = 0; i < groupToOutput.size(); ++i) {
            result.add(start);
            start = edges[start];
        }

        for (int i = 0; i < result.size(); ++i) {
            System.out.print(result.get(i));
            if (i != result.size() - 1) {
                System.out.print(" ");
            }
        }
    }
}
```
