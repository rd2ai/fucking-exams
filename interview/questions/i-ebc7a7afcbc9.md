# C++的new/delete与malloc/free在构造、释放和失败处理上有什么区别？

## 题目

比较C++动态对象创建与原始内存分配，并解释释放配对、析构与失败处理。

## 题解

普通`new`表达式会申请存储并初始化对象，类对象会执行相应构造过程；`delete`则执行析构并释放匹配的存储。`malloc`和`free`面向原始内存，使用它们管理类对象时，还需要另外处理对象生命周期。

```cpp
#include <cstdlib>
#include <memory>
#include <string>
void exampleTechGuide() {
    auto text = std::make_unique<std::string>("TechGuide");
    int* values = new int[3]{};
    delete[] values;
    void* raw = std::malloc(64);
    if (raw != nullptr) std::free(raw);
}
```
示例里智能指针负责字符串对象的析构，数组用`delete[]`，原始内存用`free`。普通抛异常形式的`new`在分配失败时通常抛出`std::bad_alloc`；`malloc`返回空指针，`nothrow new`则有另外的失败约定。

创建方式与释放方式要配对：`new/delete`、`new[]/delete[]`、`malloc/free`。混用会产生未定义行为；实际项目优先采用容器和智能指针，让所有权和释放时机更清楚。
