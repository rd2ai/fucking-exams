# 循环依赖

## 题目

### 题目描述
给定一组元素，及其依赖关系，一个元素可以依赖于多个元素(不包括自己，被依赖元素不会重复)一个元素也可被多个元素依赖。假定总是存在唯一的循环依赖，请输出该循环依赖。

### 输入描述
第一行一个正整数N，表示依赖关系的个数。

接下来每一行表示一个依赖关系，是由空格分割的多个正整数，第一个数n表示后面有n个元素，第二个数为元素编号a，后面多个数为a依赖的元素编号。

### 输出描述
一串数字，代表这个循环依赖，从最小元素编号开始，按照依赖关系依次输出，以最小元素结束。
### 样例
#### 输入

```
3
3 1 2 5
3 2 3 4
2 3 1
```

#### 输出

```
1 2 3 1
```
#### 样例说明
元素1依赖于2，5
元素2依赖于3，4
元素3依赖于1

元素编号在[1,100000]，依赖边总数不超过200000。每行开头k表示紧随其后的整数个数，其中第一个是当前元素，余下k-1个是它依赖的元素。

## 题解

### 思路
按“元素→它依赖的元素”建立有向图。DFS给节点标记三种状态：未访问、仍在当前路径、已经处理完成。只有指向“仍在当前路径”的边才说明形成环，指向已完成节点不能误判。

维护当前路径及每个路径中节点的位置。遇到u→v且v在路径中时，从v的位置到路径末尾正好是环，顺序已经符合有向依赖，无需反转。把这段旋转到最小编号开头，再在结尾补上开头编号即可。

使用显式帧记录每个节点接下来访问哪条边，避免深递归；所有连通部分都要启动搜索。题目保证唯一环，找到后即可结束。时间O(V+E)，空间O(V+E)。

#### Java

```java
import java.util.*;

public class Main {
    public static void main(String[] args) { solveTechGuide(); }
static void solveTechGuide(){FastScanner in=new FastScanner();int records=in.nextInt(),max=0;List<Integer>[]g=new ArrayList[100001];for(int i=0;i<records;i++){int k=in.nextInt(),u=in.nextInt();if(g[u]==null)g[u]=new ArrayList<>();max=Math.max(max,u);for(int j=1;j<k;j++){int v=in.nextInt();g[u].add(v);if(g[v]==null)g[v]=new ArrayList<>();max=Math.max(max,v);}}int[]state=new int[max+1],position=new int[max+1];List<Integer>path=new ArrayList<>();for(int start=1;start<=max;start++){if(g[start]==null||state[start]!=0)continue;ArrayDeque<int[]>stack=new ArrayDeque<>();state[start]=1;position[start]=path.size();path.add(start);stack.push(new int[]{start,0});while(!stack.isEmpty()){int[]frame=stack.peek();int u=frame[0];if(frame[1]==g[u].size()){state[u]=2;stack.pop();path.remove(path.size()-1);continue;}int v=g[u].get(frame[1]++);if(state[v]==0){state[v]=1;position[v]=path.size();path.add(v);stack.push(new int[]{v,0});}else if(state[v]==1){List<Integer>cycle=new ArrayList<>(path.subList(position[v],path.size()));int index=cycle.indexOf(Collections.min(cycle));StringJoiner out=new StringJoiner(" ");for(int i=0;i<=cycle.size();i++)out.add(String.valueOf(cycle.get((index+i)%cycle.size())));System.out.println(out);return;}}}}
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

#### C++

```cpp
#include <bits/stdc++.h>
using namespace std;
int solveTechGuide(){int records;cin>>records;vector<vector<int>>g(100001);vector<char>exists(100001);int maximum=0;for(int i=0;i<records;i++){int k,u;cin>>k>>u;exists[u]=true;maximum=max(maximum,u);for(int j=1;j<k;j++){int v;cin>>v;g[u].push_back(v);exists[v]=true;maximum=max(maximum,v);}}vector<int>state(maximum+1),position(maximum+1),path;for(int start=1;start<=maximum;start++){if(!exists[start]||state[start])continue;vector<pair<int,int>>stack{{start,0}};state[start]=1;position[start]=path.size();path.push_back(start);while(!stack.empty()){int u=stack.back().first;if(stack.back().second==(int)g[u].size()){state[u]=2;stack.pop_back();path.pop_back();continue;}int v=g[u][stack.back().second++];if(!state[v]){state[v]=1;position[v]=path.size();path.push_back(v);stack.push_back({v,0});}else if(state[v]==1){vector<int>cycle(path.begin()+position[v],path.end());int index=min_element(cycle.begin(),cycle.end())-cycle.begin();for(int i=0;i<=(int)cycle.size();i++){if(i)cout<<' ';cout<<cycle[(index+i)%cycle.size()];}cout<<"\n";return 0;}}}return 0;}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);return solveTechGuide();}
```
