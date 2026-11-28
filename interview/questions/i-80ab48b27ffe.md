# Windows 如何把一个域名映射到本机？

## 题目

给出本地覆盖地址的配置方式和验证方法。

## 题解

假设本机服务开在 8080 端口，你想通过 `demo.test` 访问它。在 Windows 上用管理员权限打开 `C:\Windows\System32\drivers\etc\hosts`，加一行 `127.0.0.1 demo.test`，再访问 `http://demo.test:8080`。hosts 负责把名字指到本机，端口仍由 URL 指定。

如果访问失败，先查文件是否误存成了 `hosts.txt`，再确认浏览器是否还在使用旧缓存，以及本机服务有没有监听该端口。如果要走 HTTPS，还需要服务端提供匹配 `demo.test` 的可信证书。
