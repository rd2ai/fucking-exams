# C++运行时多态的底层是怎样实现的？

## 题目

结合基类引用调用派生类方法，说明虚函数分派的常见实现，以及对象切片和析构边界。

## 题解

C++运行时多态通过基类指针或引用，在调用虚函数时选择对象动态类型的实现。虚表和虚指针是常见实现方式，具体布局由编译器与ABI决定。

#### 一次虚调用怎样找到函数
对象保存实现所需的动态类型信息，调用点据此找到对应虚函数入口。派生类覆盖虚函数后，通过基类接口也可以执行派生行为。多重继承还可能涉及多个表、多个相关指针或this调整。

```cpp
#include <iostream>
#include <memory>
struct BaseTechGuide {
    virtual ~BaseTechGuide() = default;
    virtual void speak() const { std::cout << "Base"; }
};
struct DerivedTechGuide : BaseTechGuide {
    void speak() const override { std::cout << "Derived"; }
};
int main() {
    std::unique_ptr<BaseTechGuide> p =
        std::make_unique<DerivedTechGuide>();
    p->speak(); // 输出Derived
}
```

#### 生命周期为什么重要
按值把派生对象赋给基类会发生切片，派生部分无法通过这个基类值保留。需要经基类指针删除派生对象时，基类析构通常应设计为虚函数，让销毁链正确执行。

构造与析构中的虚调用受当前生命周期阶段约束。编译器也可能在已知动态类型时去虚拟化；理解语言行为与常见实现，有助于解释性能和布局，而非死记对象固定占多少字节。

#### 按值传参为什么会切片
函数参数声明为Base并接收一个Derived值时，构造参数对象只保留Base部分。若希望保留动态分派，通常通过基类引用或指针传入，并明确对象由谁拥有。多态、对象传递和生命周期放在一起，能解释许多看似虚函数失效的现象。
