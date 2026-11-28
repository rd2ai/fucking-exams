# C++ 中 static 修饰变量、函数和类成员时分别有什么作用？

## 题目

比较块作用域、命名空间作用域和类作用域里的 static，说明名字从哪能访问、对象能活多久。

## 题解

看 static 前先看它写在哪里。函数里的静态局部变量有静态存储期，函数返回后仍保留值，名字只在所在块里可见。需要在运行时初始化时，第一次执行到声明处才初始化。C++11 起，多个线程同时到达时，初始化会同步，之后对变量做自增等修改仍需考虑并发。

写在命名空间作用域的变量或普通函数前面，static 让这个名字只在当前翻译单元内链接。全局变量本来就有静态存储期，这里的 static 主要改变链接属性。

拿两个分别编译的文件举例。假设 `a.cpp` 定义了 `static int helper() { return 1; }`，`b.cpp` 里即使声明 `int helper();` 再调用，也链接不到 `a.cpp` 中的实现。`b.cpp` 的声明找的是具有外部链接的函数。两个文件也可以各自定义同名的静态函数，各用各的。这就是「内部链接」在实际编译中的效果。

类的静态数据成员由同一个类的对象共享。静态成员函数没有 this，访问普通成员时要显式拿到对象。

```cpp
#include <iostream>

static int nextTechGuide() {
    static int calls = 0;
    return ++calls;
}

struct CounterTechGuide {
    inline static int total = 0;  // C++17
    static void add() { ++total; }
};

int main() {
    std::cout << nextTechGuide() << ' ' << nextTechGuide(); // 1 2
    CounterTechGuide::add();
}
```
