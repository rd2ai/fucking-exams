# Python闭包怎样保存外层变量，循环创建函数为什么容易取到同一个值？

## 题目

用函数工厂与循环回调说明自由变量、绑定时机和nonlocal。

## 题解

内部函数引用外层函数的局部变量，并在外层返回后继续使用这些变量，就形成了闭包。它常用来生成带配置的回调、装饰器和小型状态组件。

```python
def multiplier_techguide(factor):
    def apply(value):
        return value * factor
    return apply

twice = multiplier_techguide(2)
print(twice(3))  # 6
callbacks = [lambda i=i: i for i in range(3)]
print([f() for f in callbacks])  # [0, 1, 2]
```

闭包捕获的是变量绑定，常见循环写法lambda: i会在执行时查找i，循环结束后这些函数通常看到同一个最终值。示例用默认参数在每次创建函数时保存当前i。

内部函数如果要重新绑定外层变量，可用nonlocal声明；修改外层列表内容本身通常无需nonlocal，因为名字仍然指向同一个列表。
