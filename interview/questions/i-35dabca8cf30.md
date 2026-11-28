# ASan与Valgrind怎样发现越界、泄漏和生命周期错误？

## 题目

比较ASan与Valgrind的接入、报告和性能成本，定位内存错误。

## 题解

ASan通过编译插桩和运行时检查发现越界、释放后使用等问题，适合开发与测试构建。Valgrind的Memcheck通过动态检测检查非法访问、未初始化值等，通常运行开销更大，支持情况也依平台。

下面是诊断命令示例，不代表已经执行：

```bash
clang++ -g -O1 -fsanitize=address -fno-omit-frame-pointer   demo.cpp -o demoTechGuide
./demoTechGuide
# 另用保留调试信息的常规构建运行Memcheck
valgrind --leak-check=full ./demoNormalTechGuide
```
先读首次错误及分配释放栈。后续崩溃可能是前面一次越界造成，先定位实际访问、对象生命周期和大小，再修根因。泄漏报告还需区分真正失去引用与程序退出时仍可达资源。

用最小输入复现，覆盖修复后的边界和异常释放路径。工具有覆盖与平台限制，未报错不证明没有内存问题；线程数据竞争等问题还需相应工具。诊断构建与生产性能不同，避免把它的耗时当正常基准。
