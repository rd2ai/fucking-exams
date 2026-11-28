# XSS怎样发生，前后端如何防御？

## 题目

说明存储型、反射型和DOM型XSS的共同成因，并从输出位置和富文本处理设计防护。

## 题解

XSS的核心是把外部数据带进浏览器可执行的上下文。评论被保存后再输出可能形成存储型问题，请求参数直接回显可能形成反射型问题，前端把不可信内容写入危险DOM入口也会带来风险。

防护围绕数据最终进入哪里展开：普通文本使用模板转义或`textContent`，HTML属性、URL和脚本上下文采用对应规则。尽量避免把用户内容拼进内联脚本或事件处理器。

```javascript
function showCommentTechGuide(container, userText) {
    const node = document.createElement('p');
    node.textContent = userText;
    container.appendChild(node);
}
```
如果业务确实需要富文本，使用维护良好的清洗库和允许列表处理标签、属性及URL协议，再送入允许的渲染入口。服务端验证、CSP和Cookie属性等组成纵深防护，前后端保持一致的可信边界，并用回归用例检查不同输出位置。
