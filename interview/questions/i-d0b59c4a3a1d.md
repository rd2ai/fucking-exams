# Go怎样用map和空结构体表示集合？

## 题目

用Go的map表示商品ID集合，说明添加、判断、删除与并发边界。

## 题解

只需要判断一批商品ID是否存在时，可以使用`map[string]struct{}`。键天然唯一，空结构体表达“只关心成员关系”，值本身无需再保存布尔状态。

```go
func containsTechGuide(ids []string, target string) bool {
    set := make(map[string]struct{}, len(ids))
    for _, id := range ids {
        set[id] = struct{}{}
    }
    _, exists := set[target]
    return exists
}
```
示例先建立集合再查询。实际需要多次查询时，把集合保存并复用，避免每次重新构建；删除使用`delete(set, id)`。哈希查找通常具有较好的平均性能，但仍需要内存来保存键与map结构。

只读集合可以在安全发布后被多个goroutine读取。存在并发修改时，使用锁、线程封闭或其他合适结构；map迭代顺序也不稳定，展示排序要额外处理。
