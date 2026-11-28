# C++ RAII怎样绑定对象生命周期与资源释放？

## 题目

说明C++中RAII的资源所有权、构造析构及异常路径清理，并举出标准库用法。

## 题解

RAII把资源获取和释放交给对象生命周期管理：对象成功建立后持有资源，离开作用域或被销毁时由析构完成清理。资源可以是堆内存、文件、互斥锁或连接，不限于内存。

```cpp
#include <fstream>
#include <mutex>
#include <stdexcept>
void writeTechGuide(std::mutex& mutex) {
    std::lock_guard<std::mutex> guard(mutex);
    std::ofstream out("techguide.txt");
    if (!out) throw std::runtime_error("open failed");
    out << "TechGuide";
}
```
例子中，锁由`lock_guard`管理，文件由流对象管理。正常返回或异常展开时，已成功构造的局部对象按规则析构，所以清理逻辑能贴着所有权集中维护。

所有权决定能否复制或移动。独占资源的包装通常禁用复制，按需支持移动，避免两个对象重复释放同一资源；析构中的失败也要有清楚策略，通常避免让异常从析构路径逃出。资源依赖顺序应与成员构造、销毁顺序一起设计。
