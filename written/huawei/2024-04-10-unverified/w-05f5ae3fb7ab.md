# 云服务计费

## 题目

### 题目描述
编写一个程序为某云服务计算客户话单，输入为某云服务的计费日志和各种计费因子的计费单价的列表，计费日志内容包含时间戳、客户标识、计费因子、计费时长4个字段。日志中如果同一客户同一计费因子在相同时间戳上报多次话单只能计费一次，选先上报的日志计费。

计算每个客户的话单总费用。

### 输入描述
第1行表示计费日志的条数n，是一个正整数，范围是1<=n<=1000

第2到n+1行表示云服务的计费日志，共4列，第1列表示时间戳(是一个数字字符串，长度为10) 、第2列表示客户标识(是一个字符串，长度为1-16)，第3列表示计费因子 (是一个字符串，长度为1-16，计费因子查不到时认为计费因子单价是0），第四列表示计费时长时长（范围为0-100，当计费时长不在范围内要认为是计费日志有问题，当成计费为0处理)，这4个字段使用逗号分隔

第n+2行表示计费因子的数量m，m是一个正整数，范围是1<=m<=100

第n+3到n+2+m行表示各种计费因子的计费单价的列表，该表有2列,第1列表示计费因子 (是一个字符串，长度为1-16)，第2列表示单价(是一个正整数，范围为1~100)，这2个字段使用逗号分隔。
### 输出描述
每个客户的话单总费用，共2列，第1列表示客户名，第2列表示话单费用，2列用逗号分割，输出按客户标识字典序升序排序

### 样例
#### 输入

```
5
1627845600,client1,factorA,10
1627845605,client2,factorB,15
1627845610,client1,factorA,5
1627845610,client1,factorB,8
1627845620,client2,factorB,20
2
factorA,5
factorB,7
```

#### 输出

```
client1,131
client2,245
```

标识不含逗号或空白，价格表中的计费因子互不重复。即使首条日志时长无效，同键的后续日志也忽略；出现过的客户均输出，包括费用为0的客户。

## 题解

### 思路
按输入顺序处理日志，用(时间戳,客户标识,计费因子)作为完整去重键。第一次出现就登记；即使这条日志时长非法、费用为0，后来的同键日志也不能替换它。

合法时长乘对应因子的单价，累加到客户总费用；未知因子单价按0。每个出现过的客户都先建立0元记录，避免漏掉仅有无效日志的客户。最后按客户标识字典序输出。

去重键必须保存三个完整字段，不能无分隔拼接后再按固定长度切开，否则可变长度标识会碰撞或截错。n条日志、m种价格、c个客户，忽略字符串长度时，Python期望时间O(n+m+c log c)，Java使用TreeMap为O(m+n log(c+1))，空间O(n+m+c)。

#### Python

```python
import sys
def solveTechGuide():
    lines=iter(sys.stdin.read().splitlines());n=int(next(lines));logs=[next(lines).strip().split(',') for _ in range(n)]
    m=int(next(lines));prices={}
    for _ in range(m):
        factor,price=next(lines).strip().split(',');prices[factor]=int(price)
    seen=set();total={}
    for timestamp,client,factor,duration in logs:
        total.setdefault(client,0);key=(timestamp,client,factor)
        if key in seen:continue
        seen.add(key);duration=int(duration)
        if 0<=duration<=100:total[client]+=duration*prices.get(factor,0)
    for client in sorted(total):print(f'{client},{total[client]}')
if __name__ == "__main__":
    solveTechGuide()
```

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){Scanner in=new Scanner(System.in);int n=Integer.parseInt(in.nextLine().trim());List<String[]>logs=new ArrayList<>();for(int i=0;i<n;i++)logs.add(in.nextLine().trim().split(","));int m=Integer.parseInt(in.nextLine().trim());Map<String,Long>prices=new HashMap<>();for(int i=0;i<m;i++){String[]p=in.nextLine().trim().split(",");prices.put(p[0],Long.parseLong(p[1]));}Set<List<String>>seen=new HashSet<>();TreeMap<String,Long>total=new TreeMap<>();for(String[]log:logs){String client=log[1];total.putIfAbsent(client,0L);if(!seen.add(Arrays.asList(log[0],client,log[2])))continue;long duration=Long.parseLong(log[3]);if(duration>=0&&duration<=100)total.put(client,total.get(client)+duration*prices.getOrDefault(log[2],0L));}for(Map.Entry<String,Long>e:total.entrySet())System.out.println(e.getKey()+","+e.getValue());}
}
```
