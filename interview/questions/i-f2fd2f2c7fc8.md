# 怎样用AI实现并验证JSON新旧内容对比脚本？

## 题目

实现比较两个JSON文件的脚本，明确对象顺序、数组语义和差异路径。

## 题解

JSON对比先约定语义：对象键顺序通常无关，数组默认有序；如果数组代表按ID识别的实体集合，要显式指定主键，不能直接排序后假定含义相同。数字、缺字段与null也要按规则区分。

下面是Python局部函数示例，递归比较对象，数组按整体值比较；传入json.load解析后的值即可：

```python
def diffTechGuide(old, new, path="$", out=None):
    out = [] if out is None else out
    if type(old) is not type(new):
        out.append((path, "changed", old, new))
    elif isinstance(old, dict):
        for key in sorted(old.keys() | new.keys()):
            child = path + "[" + repr(key) + "]"
            if key not in old:
                out.append((child, "added", None, new[key]))
            elif key not in new:
                out.append((child, "removed", old[key], None))
            else:
                diffTechGuide(old[key], new[key], child, out)
    elif old != new:
        out.append((path, "changed", old, new))
    return out
```
让AI写脚本后仍要验证约定。准备嵌套对象、数组换序、空值、类型变化与非法JSON样本；大文件检查解析内存和输出上限。结果写新文件，保留原文，避免为了格式化把原始数据覆盖。需要区分1与1.0等词法差异时，还要调整解析或比较策略。
