# SpringApplication.run怎样准备环境并启动应用？

## 题目

以常见Spring Boot启动流程说明环境、容器刷新与Runner执行的关系。

## 题解

SpringApplication.run把普通main方法与Spring容器启动衔接起来。它准备启动监听与参数，建立Environment，加载配置和Profile等信息，再按应用类型创建相应ApplicationContext。

接下来准备上下文、注册配置源并刷新容器。刷新过程中处理Bean定义、条件配置、后置处理器和单例初始化等工作；Web应用还会在相关生命周期阶段准备嵌入式服务器。

Runner用于容器基本启动后的启动任务。ApplicationRunner可读取解析后的参数，CommandLineRunner接收原始参数；它们在run流程中执行，之后才进入相应就绪事件与状态阶段。具体事件名称与顺序应按使用的Boot版本核对。

自动配置基于类路径、配置与已有Bean等条件参与注册，并非扫描到任何库都无条件创建对象。启动失败时框架发布失败信息并做相应清理。面试回答宜抓主线，再结合配置加载、自动配置或Bean生命周期展开，避免把启动等同于一个组件扫描动作。
