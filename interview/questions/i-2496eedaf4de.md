# std::mutex、lock_guard与unique_lock怎样安全管理加锁和解锁？

## 题目

比较C++ mutex、lock_guard和unique_lock，展示RAII与条件等待。

## 题解

std::mutex负责lock与unlock；如果每条返回、异常分支都手动解锁，容易遗漏。lock_guard在构造时加锁、析构时解锁，用RAII把锁生命周期绑到作用域。

unique_lock也管理锁，但支持延迟加锁、尝试、移动与临时解锁，功能更多。条件变量等待需要在等待期间释放锁、唤醒后重新获得，因此常使用unique_lock。

```cpp
#include <condition_variable>
#include <mutex>
std::mutex mutexTechGuide;
std::condition_variable cvTechGuide;
bool readyTechGuide = false;
void waitTechGuide() {
    std::unique_lock<std::mutex> lockTechGuide(mutexTechGuide);
    cvTechGuide.wait(lockTechGuide, [] { return readyTechGuide; });
}
void signalTechGuide() {
    { std::lock_guard<std::mutex> lockTechGuide(mutexTechGuide);
      readyTechGuide = true; }
    cvTechGuide.notify_one();
}
```
等待要检查谓词，处理虚假唤醒与通知先后。只需固定作用域互斥时，lock_guard更简单；多把锁可以评估scoped_lock等组合能力，避免死锁。锁管理对象本身也有所有权和可复制限制，不能无意复制共享持锁责任。
