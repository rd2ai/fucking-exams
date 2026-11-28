# 寻找最合适的申请领导

## 题目

### 题目描述
小滴所在的企业中，每个员工在请求授权的时候都需要向他上面的某一级领导提出申请。

为了避免混乱，一个员工只会向他的上级领导中技术能力与他最相近的那位领导提出申请。现在小滴想知道每个人的申请对象是谁。

小滴所在企业的组织架构可以用一棵有根树来描述。即除了树根对应的最高领导以外，每个人都有唯一的一个直属领导。

同时，每个员工的技术能力均可以用一个正整数表示，称为技术等级。两个人之间的技术能力越近则他们的技术等级之差的绝对值越小。

### 输入描述
第一行有一个正整数 n(2≤n≤100000)。n 代表该员工所在企业中的员工数量。

第二行有 n-1个正整数，第i个数 fi(i<fi≤n)代表编号为i的员工的直属领导是fi，编号为n的员工是没有直属领导的最高级领导。

第三行有n个正整数，第i个数ai代表编号为i的员工的技术等级。技术等级的范围在1到n之间。
### 输出描述
在一行中输出 n-1 个以空格分隔的正整教，行未不能有空格。

第i个代表编号为i的员工请求授权时的申请对象。

如果某个员工有个技术能力与他最相近的上级领导，则他会选择在组织架构上离他最近的那一位。
### 样例
#### 输入

```
6
3 3 5 5 6
2 5 4 1 3 6
```

#### 输出

```
5 3 5 5 6
```

## 题解

### 思路
候选只能是当前节点的祖先，先按技术差的绝对值最小选择，技术差相同时选择深度更大、组织上更近的祖先，不能用编号更小代替。

遍历树时维护当前根到父节点路径上的技术等级。最近的技术值只可能是当前等级的前驱或后继；同一等级出现多个祖先时，用栈保存它们，栈顶就是最近的那个。

进入节点先查询，再把自己入栈；退出时弹出并恢复旧栈顶。这样兄弟分支不会互相污染，同等级祖先也不会被一次delete全删掉。使用迭代进入/退出事件避免递归过深。

Java用TreeMap找前驱后继，Go利用技术等级在1到n的范围，用树状数组维护哪些等级当前存在，并按排名找前驱后继。时间O(n log n)，空间O(n)。

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){FastScanner in=new FastScanner();int n=in.nextInt();List<Integer>[]children=new ArrayList[n];for(int i=0;i<n;i++)children[i]=new ArrayList<>();for(int i=0;i<n-1;i++)children[in.nextInt()-1].add(i);int[]skill=new int[n],depth=new int[n],answer=new int[n-1];for(int i=0;i<n;i++)skill[i]=in.nextInt();TreeMap<Integer,ArrayDeque<Integer>>active=new TreeMap<>();ArrayDeque<Integer>events=new ArrayDeque<>();events.push(n);while(!events.isEmpty()){int event=events.pop(),u=Math.abs(event)-1;if(event<0){ArrayDeque<Integer>stack=active.get(skill[u]);stack.pop();if(stack.isEmpty())active.remove(skill[u]);continue;}if(u!=n-1){int best=-1;Map.Entry<Integer,ArrayDeque<Integer>>lo=active.floorEntry(skill[u]),hi=active.ceilingEntry(skill[u]);for(Map.Entry<Integer,ArrayDeque<Integer>>entry:Arrays.asList(lo,hi))if(entry!=null){int v=entry.getValue().peek();if(best<0||Math.abs(skill[v]-skill[u])<Math.abs(skill[best]-skill[u])||(Math.abs(skill[v]-skill[u])==Math.abs(skill[best]-skill[u])&&depth[v]>depth[best]))best=v;}answer[u]=best+1;}active.computeIfAbsent(skill[u],k->new ArrayDeque<>()).push(u);events.push(-event);for(int v:children[u]){depth[v]=depth[u]+1;events.push(v+1);}}StringJoiner out=new StringJoiner(" ");for(int v:answer)out.add(String.valueOf(v));System.out.println(out);}
    static class FastScanner {
        private final java.io.InputStream in = System.in;
        private final byte[] buffer = new byte[1 << 16];
        private int pos, size;
        private int read() {
            if (pos >= size) {
                try { size = in.read(buffer); pos = 0; }
                catch (java.io.IOException e) { throw new java.io.UncheckedIOException(e); }
                if (size < 0) return -1;
            }
            return buffer[pos++];
        }
        String next() {
            StringBuilder s = new StringBuilder();
            int c; do { c = read(); } while (c >= 0 && c <= 32);
            while (c > 32) { s.append((char)c); c = read(); }
            return s.toString();
        }
        int nextInt() { return Integer.parseInt(next()); }
        long nextLong() { return Long.parseLong(next()); }
    }

}
```

#### Go

```go
package main
import("bufio";"fmt";"os")
func main(){in:=bufio.NewReader(os.Stdin);out:=bufio.NewWriter(os.Stdout);defer out.Flush();var n int;fmt.Fscan(in,&n);children:=make([][]int,n);for i:=0;i<n-1;i++{var p int;fmt.Fscan(in,&p);children[p-1]=append(children[p-1],i)};skill:=make([]int,n);for i:=range skill{fmt.Fscan(in,&skill[i])};tree:=make([]int,n+1);add:=func(x,delta int){for x<=n{tree[x]+=delta;x+=x&-x}};sum:=func(x int)int{answer:=0;for x>0{answer+=tree[x];x-=x&-x};return answer};kthTechGuide:=func(k int)int{position:=0;step:=1;for step*2<=n{step*=2};for step>0{next:=position+step;if next<=n&&tree[next]<k{position=next;k-=tree[next]};step/=2};return position+1};top:=make([]int,n+1);previous:=make([]int,n);depth:=make([]int,n);answer:=make([]int,n-1);events:=[]int{n};for len(events)>0{event:=events[len(events)-1];events=events[:len(events)-1];if event<0{u:=-event-1;top[skill[u]]=previous[u];if previous[u]==0{add(skill[u],-1)};continue};u:=event-1;if u!=n-1{best:=-1;ranks:=[]int{};le,lt,total:=sum(skill[u]),sum(skill[u]-1),sum(n);if le>0{ranks=append(ranks,le)};if lt<total{ranks=append(ranks,lt+1)};for _,rank:=range ranks{v:=top[kthTechGuide(rank)]-1;diff:=skill[v]-skill[u];if diff<0{diff=-diff};old:=0;if best>=0{old=skill[best]-skill[u];if old<0{old=-old}};if best<0||diff<old||(diff==old&&depth[v]>depth[best]){best=v}};answer[u]=best+1};previous[u]=top[skill[u]];if previous[u]==0{add(skill[u],1)};top[skill[u]]=u+1;events=append(events,-event);for _,v:=range children[u]{depth[v]=depth[u]+1;events=append(events,v+1)}};for i,v:=range answer{if i>0{fmt.Fprint(out," ")};fmt.Fprint(out,v)};fmt.Fprintln(out)}
```
