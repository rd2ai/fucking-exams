# 含const或引用成员时，C++隐式移动构造和移动赋值有什么边界？

## 题目

区分C++隐式移动构造和移动赋值，分析const成员与引用成员的影响。

## 题解

移动构造为一个新对象初始化成员，移动赋值则修改一个已经存在的对象。这两个阶段的要求不同，因此类含const或引用成员时，要分别判断。

const标量可以在构造时初始化，引用成员也可以绑定；默认移动构造可能仍可用。const对象类型成员通常无法调用接收非const右值的移动构造，可能转而使用拷贝，具体取决于该成员提供的构造函数。

赋值要求成员可被重新赋值。引用成员不能重新绑定，const成员也不能被普通赋值，因此相关默认移动赋值通常被定义为删除。下面是C++17类型性质示例：

```cpp
#include <type_traits>
struct RecordTechGuide {
    const int id;
    int& ref;
};
static_assert(std::is_move_constructible_v<RecordTechGuide>);
static_assert(!std::is_move_assignable_v<RecordTechGuide>);
```
此外，用户声明拷贝构造、拷贝赋值或析构等特殊成员，会影响隐式移动成员是否生成。类型特征“可从右值构造”也可能通过拷贝实现，判断性能时还要看真正选中的重载与成员行为。
