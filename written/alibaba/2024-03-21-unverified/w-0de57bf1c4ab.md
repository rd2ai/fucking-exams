# 根到叶节点的路径总和

## 题目

### 题目描述
给你二叉树的根节点root和一个整数目标和targetSum，找出所有从根节点到叶子节点路径总和等于给定目标和的路径。叶子节点是指没有子节点的节点。
### 样例

#### 输入
root = [5,4,8,11,null,13,4,7,2,null,null,null,1], targetSum = 22

#### 输出

[[5,4,11,2]]
#### 样例说明
等于目标和的根节点到叶节点路径如上图所示。

使用pathSum(root,targetSum)函数入口；TreeNode由评测平台提供。0≤节点数≤5000，节点值与targetSum为32位整数。

## 题解

### 思路
深度优先遍历时维护当前路径及还需要凑出的和。进入节点就把它加入路径、减去它的值；只有左右孩子都为空且剩余和为0，才复制当前路径加入答案。

到达和为目标的内部节点不能提前记录，因为路径必须以叶子结尾。节点值可能为负数，剩余和变负也不能直接剪枝。

离开节点时弹出路径末尾，使兄弟分支共用路径但互不污染。实现用进入/退出事件代替递归，并让结果只在本次调用内保存，避免重复调用累积旧答案。若总输出路径长度为P，时间O(n+P)，额外空间O(h+P)，h为树高。

#### Python

```python
class TechGuideSolution:
    def pathSum(self,root,targetSum):
        result=[];path=[]
        if root is None:return result
        events=[(root,targetSum,False)]
        while events:
            node,remaining,leaving=events.pop()
            if leaving:path.pop();continue
            path.append(node.val);remaining-=node.val
            if node.left is None and node.right is None and remaining==0:result.append(path[:])
            events.append((node,remaining,True))
            if node.right is not None:events.append((node.right,remaining,False))
            if node.left is not None:events.append((node.left,remaining,False))
        return result
    # TechGuide: TreeNode由评测平台提供。
```

#### Java

```java
import java.util.*;
// TreeNode由评测平台提供。
public class TechGuideSolution {
 static class Frame{TreeNode node;long remaining;boolean leaving;Frame(TreeNode n,long r,boolean l){node=n;remaining=r;leaving=l;}}
 public List<List<Integer>>pathSum(TreeNode root,int targetSum){List<List<Integer>>result=new ArrayList<>();List<Integer>path=new ArrayList<>();if(root==null)return result;ArrayDeque<Frame>events=new ArrayDeque<>();events.push(new Frame(root,targetSum,false));while(!events.isEmpty()){Frame f=events.pop();if(f.leaving){path.remove(path.size()-1);continue;}TreeNode node=f.node;path.add(node.val);long remaining=f.remaining-node.val;if(node.left==null&&node.right==null&&remaining==0)result.add(new ArrayList<>(path));events.push(new Frame(node,remaining,true));if(node.right!=null)events.push(new Frame(node.right,remaining,false));if(node.left!=null)events.push(new Frame(node.left,remaining,false));}return result;}
}
```
