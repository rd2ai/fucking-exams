# Go defer何时执行，怎样捕获参数并影响返回值？

## 题目

解释Go defer的参数求值、后进先出和对命名返回值的影响。

## 题解

defer把函数调用登记到当前函数退出时执行，常用于关闭文件、解锁和清理资源。多个defer按登记顺序的逆序执行，类似后进先出。

调用参数在登记时求值，闭包直接读取外层变量则是在执行时读取。下面两个defer展示了这种差异：

```go
package main
import "fmt"
func valueTechGuide() (n int) {
    n = 1
    defer fmt.Println("参数", n)
    defer func() { n++ }()
    n = 3
    return n
}
func main() { fmt.Println("结果", valueTechGuide()) }
```
执行return时先把返回表达式赋给命名返回变量n，再执行defer。闭包把n从3改为4，之后打印参数的defer仍输出登记时保存的1，最终调用者拿到4。

如果函数返回匿名结果，defer修改某个普通局部变量，通常不会改变已经确定的返回值。循环中登记大量defer，会等整个函数结束才统一清理；资源需要逐轮释放时，可以把一次迭代封装为小函数，或明确及时关闭。
