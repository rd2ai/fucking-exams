# 查找知识图谱中的实例

## 题目

### 题目描述
知识图谱是一种结构化的语义网络，用于描述物理世界中的概念及其实例的相关关系。可以把知识图谱看成是一种有向图，图中的点是概念或实例，图中的边是概念及其实例的相关关系。

现定义一种简单的知识图谱

概念：包括父概念及其子概念，通过subClassOf关系关联，父子概念可以有多个层级；
实例:仅和概念之间通过instanceOf关系关联:
关系:以三元组的形式表示，三元组是一个以空格为成员间分隔符的字符串。例如"student subClassOf person"表示student是person的子概念，"apple instanceOf fruit"表示apple是概念fruit的实例。
给定一个知识图谱，请编写一个方法，可以根据一个概念查找其所有的实例。如果一个概念拥有子概念，那么返回的结果需要包含其所有子概念的实例;如果输入的概念没有实例，则返回字符串"empty"(说明:输出字符串文本不需要包含引号)。

给定的图谱满足以下限制:
1、有向图中不存在环路
2、所有点和关系的定义对大小写敏感

输入描述：
输入第1行，表示图谱中关系的数量n，取值范围[1,10000]
从第2行到n+1行，表示图谱中的关系，每一行是一个关系三元组第n+2行，表示待查找的元节点，是关系三元组中存在的点。
每行字符的长度不超过100。

```bash
3
student subClassOf person
Tom instanceOf student
Marry instanceOf person
person
```

输出描述
按字典序升序排列的字符串数组，其内容是概念及其子概念的所有实例。

```bash
Marry Tom
```
解释:
student是person的子概念，Tom是student的实例，Marry是person的
实例，Marry的字典序小于Tom，所以返回Marry Tom。

## 题解

### 思路
输入“子概念 subClassOf 父概念”，查询时却需要从父概念找到所有后代，所以将这类边反向存成“父→子”。实例关系则按所属概念存入列表。

从目标概念BFS或DFS，收集每个到达概念的实例。使用访问集合避免多继承路径重复遍历概念，用有序集合对实例去重并按字典序输出；没有实例时输出empty。

不能为每个名字只保存一个父亲：同一子概念可以属于多个父概念，单值映射会覆盖关系。

设关系数为E、节点数为V、结果数为I，时间复杂度 O(V+E+I log I)，空间复杂度 O(V+E)。

#### C++

```cpp
#include <iostream>
#include <string>
#include <vector>
#include <unordered_map>
#include <unordered_set>
#include <set>
using namespace std;
void solveTechGuide(){
    int n;cin>>n;unordered_map<string,vector<string>> children,instances;
    for(int i=0;i<n;i++){string a,type,b;cin>>a>>type>>b;if(type=="subClassOf")children[b].push_back(a);else if(type=="instanceOf")instances[b].push_back(a);}
    string target;cin>>target;vector<string> queue{target};unordered_set<string> seen{target};set<string> answer;
    for(size_t i=0;i<queue.size();i++){string current=queue[i];for(const string &name:instances[current])answer.insert(name);for(const string &child:children[current])if(seen.insert(child).second)queue.push_back(child);}
    if(answer.empty())cout<<"empty";else{bool first=true;for(const auto &name:answer){if(!first)cout<<' ';first=false;cout<<name;}}cout<<'\n';
}
int main(){solveTechGuide();}
```
