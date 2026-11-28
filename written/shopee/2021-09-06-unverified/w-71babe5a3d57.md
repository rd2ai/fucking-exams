# 字符串的不重复全排列

## 题目

### 题目描述
给定字符串s，返回使用其中全部字符形成的所有不同排列。相同字符交换得到的重复字符串只输出一次，结果顺序不限。

### 函数说明
实现 `public String[] permutation(String s)`。沿用原接口约定，null或空串返回空数组。

### 示例
s="aab"，可返回["aab","aba","baa"]。

## 题解

### 思路
从左到右确定排列的每个位置。处理位置pos时，将后面某个字符交换到pos，再递归处理下一位；返回后交换回来，恢复现场。

同一层用集合记录已经放到pos的字符。若某字符已试过，再拿另一个相同字符放到这里，只会产生重复结果，可以跳过；不同层仍然可以继续使用其他位置上的相同字符。

结果列表在每次函数调用时重新创建，避免多次调用混入旧答案。若有P个不同排列，输出至少需O(Pn)，搜索的最坏时间为O(n×n!)；结果空间O(Pn)，递归和每层去重集合最坏额外空间O(n²)。

#### Java

```java
import java.util.*;
public class Solution {
    public String[] permutation(String s){
        if(s==null||s.isEmpty())return new String[0];List<String> answer=new ArrayList<>();permuteTechGuide(s.toCharArray(),0,answer);return answer.toArray(new String[0]);
    }
    private void permuteTechGuide(char[] a,int pos,List<String> answer){
        if(pos==a.length){answer.add(new String(a));return;}Set<Character> used=new HashSet<>();
        for(int i=pos;i<a.length;i++)if(used.add(a[i])){swapTechGuide(a,pos,i);permuteTechGuide(a,pos+1,answer);swapTechGuide(a,pos,i);}
    }
    private void swapTechGuide(char[] a,int i,int j){char c=a[i];a[i]=a[j];a[j]=c;}
}
```
