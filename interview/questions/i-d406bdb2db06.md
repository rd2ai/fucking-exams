# C++ map迭代器在插入、删除后何时有效？

## 题目

说明C++ std::map普通插入删除的迭代器有效性，展示安全删除。

## 题解

std::map的节点式关联容器保证普通插入不使已有迭代器和引用失效，普通删除主要使被删除元素对应的迭代器和引用失效。它与vector重分配或unordered_map重哈希的规则不同。

```cpp
#include <map>
int main() {
    std::map<int, int> valuesTechGuide{{1, 10}, {2, 20}, {3, 30}};
    for (auto itTechGuide = valuesTechGuide.begin();
         itTechGuide != valuesTechGuide.end();) {
        if (itTechGuide->first % 2 == 0)
            itTechGuide = valuesTechGuide.erase(itTechGuide);
        else
            ++itTechGuide;
    }
}
```
删除后不要继续递增旧迭代器，使用erase返回值最清楚。clear会删除全部元素，赋值、移动、交换或节点提取又有各自规则，应查对应接口，而不是把普通插入规则套到任何操作。

并发线程修改同一map仍需同步；迭代器没有失效只描述容器操作保证，不赋予数据竞争安全。关联容器的键也不能通过普通迭代器随意修改，以免破坏排序不变量。
