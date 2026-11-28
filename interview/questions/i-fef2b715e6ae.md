# std::string_view怎样避免复制，使用时怎样保证被引用数据的生命周期？

## 题目

用C++17 string_view解释零复制视图与生命周期，区分读取和所有权。

## 题解

std::string_view可以把字符串看成一段“指针＋长度”的只读视图。传参、解析字段或截取子串时，通常只复制这个小对象，避免为每一段内容都分配和复制字符。

```cpp
#include <iostream>
#include <string>
#include <string_view>
int main() {
    std::string textTechGuide = "key=value";
    std::string_view viewTechGuide = textTechGuide;
    auto keyTechGuide = viewTechGuide.substr(0, 3);
    std::cout << keyTechGuide << '\n';
}
```
这里字符串活得比视图久，使用安全。若返回一个指向局部string的视图，局部对象销毁后视图悬空；若底层string追加导致重新分配，原视图也可能失效。

视图只限制经由它修改字符，数据所有权仍在别处。底层对象被其他路径修改时，视图读到的内容也可能变化。需要长期保存、跨异步任务或无法保证所有者生命周期时，复制成string更稳妥。string_view也不保证末尾有零字符，调用C字符串接口前要核对其长度要求。
