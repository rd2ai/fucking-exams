# 招募工人的最短项目完成时间

## 题目

### 整理题意
有若干独立项目，第i项耗时worklist[i]。初始有workers名空闲工人，招募耗时固定为recruitTime。

一名空闲工人可以花recruitTime时间招募一人，完成后变成两名空闲工人；招募期间不能做项目。新工人也能继续招募。工人一旦开始做项目，就不再招募，且只完成这一项项目。

所有人可并行工作，项目不可中断。求全部项目最早完成时间。

### 函数说明
Java实现long minFinishTimeTechGuide(int[] worklist,int workers,int recruitTime)。

### 示例
worklist=[3,4]，workers=1，recruitTime=1，结果5。

## 题解

### 思路
把每个项目看作一棵招募树的叶子。一个工人要处理两组项目，先招募一次，再让两名工人并行执行，因此两组完成时间a、b合成一组后的时间为recruitTime+max(a,b)。

反向考虑，反复合并完成时间最短的两组，直到组数不超过初始工人数。两个最短任务可以安排在最深的同一对兄弟叶子，交换它们与更长任务不会增加最晚完成时间；折叠这对后继续应用同样选择。

用最小堆取最短两组，合并后放回；剩余组的最大完成时间为答案。时间复杂度O(n log n)，空间复杂度O(n)。

#### Java

```java
import java.util.PriorityQueue;

class Solution {
    public long minFinishTimeTechGuide(int[] worklist, int workers, int recruitTime) {
        if (workers < 1 || recruitTime < 0) throw new IllegalArgumentException();
        PriorityQueue<Long> heap = new PriorityQueue<>();
        for (int duration : worklist) {
            if (duration < 0) throw new IllegalArgumentException();
            heap.offer((long) duration);
        }
        if (heap.isEmpty()) return 0;
        while (heap.size() > workers) {
            heap.poll();
            long longer = heap.poll();
            heap.offer(longer + recruitTime);
        }
        long answer = 0;
        for (long finish : heap) answer = Math.max(answer, finish);
        return answer;
    }
}
```
