# std::vector怎样扩容、搬迁元素，如何降低重新分配开销？

## 题目

说明C++ vector容量增长、元素搬迁和迭代器失效，展示reserve的使用。

## 题解

vector把元素放在连续存储中。追加超过capacity时，需要分配更大的空间，把已有元素移动或复制过去，再释放旧存储；因此一次触发扩容的追加可能是线性成本。

实现通常按增长策略保留额外容量，使连续追加具有摊还常数复杂度，但增长倍率不是标准统一规定。元素能否安全移动，也会影响实现选择复制还是移动及异常保证。

```cpp
#include <vector>
int main() {
    std::vector<int> valuesTechGuide;
    valuesTechGuide.reserve(1000);
    for (int i = 0; i < 1000; ++i) {
        valuesTechGuide.push_back(i);
    }
}
```
reserve增加容量，resize改变元素数量。预估数量时先reserve可以减少搬迁；每次追加前都reserve(size+1)反而可能破坏增长收益。

发生重分配时，指向旧元素的引用、指针和迭代器失效；没有重分配的插入也有相应失效范围。清空元素后容量通常仍保留，收缩请求是否释放则依接口和实现保证。需要稳定地址时应重新评估容器与所有权设计。
