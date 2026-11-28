# 分裂链表

## 题目

### 题目描述

小腾拿到了一个链表。她准备将这个链表断裂成两个链表，再拼接到一起，使得链表从头节点到尾部升序。你能帮小腾判断能否达成目的吗？

给定的为一个链表数组，你需要对于数组中每个链表进行一次“是”或者“否”的答案回答，并返回布尔数组。

每个链表的长度不小于 2，且每个链表中不包含两个相等的元素。所有链表的长度之和保证不超过10^5。

断开位置必须位于相邻节点之间，得到两个非空连续链表。拼接时可以交换两段的先后顺序，但不能反转段内节点。

## 题解

### 思路
断开后只有两段，且每段内部的顺序不变。若原链表已经严格递增，任意断开再按原顺序接回即可。

否则必须在唯一的下降位置断开：出现两次下降，无论在哪里断，至少一段内部仍不递增。两段各自递增后，只需检查后段的尾值是否小于前段的头值；满足时把后段放在前面即可，否则无解。

实现扫描每个链表，记录递增段数及两段的首尾，不需要真正修改指针。所有链表总长度为L，时间O(L)，除返回数组外额外空间O(1)。

#### Java

```java
// TechGuide 参考实现
class ListNode {
    int val;
    ListNode next = null;

    public ListNode(int val) {
        this.val = val;
    }
}

public class SortableLinkedLists {
    public boolean[] canBeSorted(ListNode[] lists) { return checkTechGuide(lists); }
    private boolean[] checkTechGuide(ListNode[] lists) {
        int n = lists.length;
        boolean[] ans = new boolean[n];

        // 遍历每个链表
        for (int i = 0; i < n; ++i) {
            ans[i] = true;
            ListNode head = lists[i];
            int cnt = 1, left = head.val, right = head.val, leftThreshold = -1, rightThreshold = -1;

            // 遍历当前链表的所有节点
            while (head != null) {
                if (cnt == 1) {
                    if (right <= head.val) {
                        right = head.val;
                    } else {
                        ++cnt;
                        leftThreshold = head.val;
                        rightThreshold = head.val;
                    }
                } else {
                    if (rightThreshold <= head.val) {
                        rightThreshold = head.val;
                    } else {
                        ans[i] = false;
                        break;
                    }
                }
                head = head.next; // 移动到下一个节点
            }

            // 检查是否有两个节点都不符合升序排列的情况
            if (cnt == 2 && !(right <= leftThreshold || rightThreshold <= left)) {
                ans[i] = false;
            }
        }
        return ans;
    }
}
```

#### Python

```python
class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None

class Solution:
    def can_be_sorted(self, lists):
        return self.checkTechGuide(lists)

    def checkTechGuide(self, lists):
        n = len(lists)
        ans = [True] * n

        # 遍历每个链表
        for i in range(n):
            head = lists[i] # 获取当前链表的头节点
            cnt = 1
            left, right = head.val, head.val
            left_threshold, right_threshold = -1, -1

            # 遍历当前链表的所有节点
            while head:
                if cnt == 1:
                    if right <= head.val:
                        right = head.val
                    else:
                        cnt += 1
                        left_threshold = head.val
                        right_threshold = head.val
                else:
                    if right_threshold <= head.val:
                        right_threshold = head.val
                    else:
                        ans[i] = False
                        break
                head = head.next # 移动到下一个节点

            # 检查是否有两个节点都不符合升序排列的情况
            if cnt == 2 and not (right <= left_threshold or right_threshold <= left):
                ans[i] = False
        return ans
```
