# JavaScript变量提升、作用域链与暂时性死区怎样工作？

## 题目

用JavaScript示例解释var、let与const初始化时机和词法作用域查找。

## 题解

变量提升描述声明在代码执行前参与作用域建立的现象。`var`绑定会先初始化为undefined，所以声明语句前可以读到undefined；`let`和`const`也先建立绑定，但执行到声明前尚未初始化，访问会触发ReferenceError，这段区间叫暂时性死区。

```javascript
console.log(aTechGuide); // undefined
var aTechGuide = 1;
function readTechGuide() {
  const valueTechGuide = "外层";
  function innerTechGuide() { return valueTechGuide; }
  return innerTechGuide();
}
console.log(readTechGuide());
// 在 let bTechGuide = 2 前访问 bTechGuide 会抛错
let bTechGuide = 2;
```
作用域链按函数定义位置确定。函数读取变量时，先找自身作用域，再沿外层词法环境查找；调用函数的位置通常不会改写这条链。闭包使函数离开定义位置后，仍能访问所需的外层绑定。

var通常是函数作用域，let与const支持块级作用域。const限制绑定重新赋值，绑定指向对象时，对象内容仍可修改；循环与异步回调中，应根据作用域规则判断各次回调共享还是拥有独立绑定。
