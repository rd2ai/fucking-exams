# Python的可变与不可变对象有什么区别，为什么默认列表参数会共享？

## 题目

结合赋值、容器修改和函数默认参数说明对象行为。

## 题解

list、dict和set通常可以原地修改，int、str和tuple的对象内容保持不变。赋值让名字绑定到对象；两个名字绑定同一列表时，原地修改通过任一名字都能观察到。

```python
def add_techguide(value, items=None):
    if items is None:
        items = []
    items.append(value)
    return items

first = add_techguide(1)
second = add_techguide(2)
print(first, second)  # [1] [2]
```

若把参数写成items=[]，这个列表在函数定义时创建，省略实参的后续调用会继续使用它。用None作默认值，再在函数体内创建列表，可让每次默认调用获得独立容器。

tuple自身固定的是各个元素引用。若元素中有一个list，该list仍然能被修改。浅拷贝只复制外层容器，内层对象可能继续共享，处理嵌套结构时需要按需求决定复制深度。
