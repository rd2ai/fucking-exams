# 最多翻转 k 个零的连续一

## 题目

### 题目描述
给定只含 0、1 的数组 arr，可以把其中最多 k 个 0 改成 1。求修改后最长连续 1 的长度，k≥0。

### 函数说明
实现 `public static int GetMaxConsecutiveOnes(int[] arr, int k)`，空数组返回 0。

### 示例
输入：arr=[1,1,1,0,0,1]，k=2。
输出：6。
说明：把两个 0 改成 1 后，整个数组都是 1。

## 题解

### 思路
先把问题换成选区间：最终想连成的一段1，原来最多只能有k个0。选定区间后把其中的0翻转，区间内就全是1，所以只要求最长的“0不超过k个”的窗口。

右端每次加入一个元素，遇到0就增加计数。若0超过k个，左端持续右移，直到窗口重新合法；此时用窗口长度更新答案。以[1,0,0,1]、k=1为例，第二个0进入时必须移走前面的0，不能继续保留包含两个0的整段。

左端被移除的位置在当前右端下已经不合法，后续右端再增加元素也不会让0变少，所以丢弃它们不会错过更优方案。两个指针各移动至多n次，时间O(n)，额外空间O(1)。

#### Java

```java
public class Solution {
    public static int GetMaxConsecutiveOnes(int[] arr,int k){return longestTechGuide(arr,k);}
    private static int longestTechGuide(int[] arr,int k){
        int left=0,zeros=0,answer=0;
        for(int right=0;right<arr.length;right++){
            if(arr[right]==0)zeros++;
            while(zeros>k){if(arr[left++]==0)zeros--;}
            answer=Math.max(answer,right-left+1);
        }
        return answer;
    }
}
```
