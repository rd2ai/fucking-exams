# MiniMax面试真题

收录 **68 道题** · 涉及 **11 场考察** · 截至 2026-11-24

按题库收录的独立考察场次排序。同频先看最近考察，标「约」的日期来自估算。

| 排名 | 题目 | 考察场次 | 最近考察 | 涉及岗位 |
| --- | --- | --- | --- | --- |
| 1 | [Go的net/http和netpoll怎样处理连接，为什么大量网络等待不需要等量线程？](../questions/i-fd7967f10a8c.md) | 2 | 约 2026-10-31 | 后端 |
| 2 | [select、poll和epoll有什么区别？](../questions/i-84a6e76b94ba.md) | 2 | 约 2026-10-31 | 后端 |
| 3 | [Redis为什么快，哪些操作仍会拖慢它？](../questions/i-b3a114f96234.md) | 2 | 约 2026-10-30 | 后端 |
| 4 | [Go的GMP调度模型怎样工作，P和I/O阻塞怎样处理？](../questions/i-a6f551ec56c0.md) | 2 | 约 2026-10-30 | AI Infra / Agent开发 / AI全栈、后端 |
| 5 | [Agent接入层、核心层、工具层和平台层怎样分工？](../questions/i-d3030ae1480b.md) | 2 | 约 2026-09-01 | AI Infra / Agent开发 / AI全栈、后端 |
| 6 | [进程、线程和协程各自解决什么问题？](../questions/i-c10f27e42f7b.md) | 2 | 约 2024-10-17 | 后端 |
| 7 | [ReAct和Plan-and-Execute怎样执行任务，各适合什么场景？](../questions/i-acc9655f1aa5.md) | 1 | 约 2026-11-02 | AI Infra / Agent开发 / AI全栈 |
| 8 | [Agent怎样建立评测集并评估轨迹、工具调用和最终回答？](../questions/i-a74661819c5a.md) | 1 | 约 2026-11-02 | AI Infra / Agent开发 / AI全栈 |
| 9 | [大模型为什么产生幻觉，怎样降低影响？](../questions/i-66ec348b53f1.md) | 1 | 约 2026-11-02 | AI Infra / Agent开发 / AI全栈 |
| 10 | [Agent工具返回结果应该包含哪些信息？](../questions/i-440f9c63ab15.md) | 1 | 约 2026-11-02 | AI Infra / Agent开发 / AI全栈 |
| 11 | [Function Calling怎样完成调用闭环并处理格式异常或漏调工具？](../questions/i-3e10011a6e6e.md) | 1 | 约 2026-11-02 | AI Infra / Agent开发 / AI全栈 |
| 12 | [Agent系统怎样记录调用轨迹、状态、成本和错误？](../questions/i-2dfbb3d3a0d3.md) | 1 | 约 2026-11-02 | AI Infra / Agent开发 / AI全栈 |
| 13 | [Agent调用工具失败时，怎么处理才可靠？](../questions/i-28641ee02862.md) | 1 | 约 2026-11-02 | AI Infra / Agent开发 / AI全栈 |
| 14 | [Agent的短期记忆和长期记忆怎么设计？](../questions/i-19a563d6408b.md) | 1 | 约 2026-11-02 | AI Infra / Agent开发 / AI全栈 |
| 15 | [上下文超长时，滑动窗口和动态摘要怎样取舍？](../questions/i-0cf35d9da8dd.md) | 1 | 约 2026-11-02 | AI Infra / Agent开发 / AI全栈 |
| 16 | [Agent怎样识别重复尝试并终止无效循环？](../questions/i-01bf0f5261dd.md) | 1 | 约 2026-11-02 | AI Infra / Agent开发 / AI全栈 |
| 17 | [Kafka分区与消费组怎样组织多实例消费？](../questions/i-f925b8fc8fd0.md) | 1 | 约 2026-10-31 | 后端 |
| 18 | [Redis分布式锁怎样加锁、续期和安全释放？](../questions/i-f8bb657ea699.md) | 1 | 约 2026-10-31 | 后端 |
| 19 | [阻塞、非阻塞、同步和异步I/O有什么区别？](../questions/i-f77b04e5a340.md) | 1 | 约 2026-10-31 | 后端 |
| 20 | [模型API返回429或5xx时怎样限流、退避重试与降级？](../questions/i-b697923c602a.md) | 1 | 约 2026-10-31 | 后端 |
| 21 | [Go Context怎样传播超时、取消与请求级状态？](../questions/i-b0a82cae3bfa.md) | 1 | 约 2026-10-31 | 后端 |
| 22 | [Redlock怎样在多个Redis节点加锁，有哪些时钟和故障假设？](../questions/i-aadb0dec0ed2.md) | 1 | 约 2026-10-31 | 后端 |
| 23 | [本地消息表加定时任务，解决了什么问题？](../questions/i-a6892da7b622.md) | 1 | 约 2026-10-31 | 后端 |
| 24 | [消息从生产到消费怎样可靠投递并处理失败？](../questions/i-98f5f240de2a.md) | 1 | 约 2026-10-31 | 后端 |
| 25 | [Go什么情况下会发生内存逃逸，如何查看和降低分配？](../questions/i-7d3c30e6b8fa.md) | 1 | 约 2026-10-31 | 后端 |
| 26 | [熔断、限流和降级分别解决什么问题，怎样配合？](../questions/i-732819e48102.md) | 1 | 约 2026-10-31 | 后端 |
| 27 | [GC为什么需要Stop The World，怎样影响业务线程？](../questions/i-3f1be49d2269.md) | 1 | 约 2026-10-31 | 后端 |
| 28 | [Go垃圾回收怎样并发标记并用写屏障保证正确性？](../questions/i-26135d49d80f.md) | 1 | 约 2026-10-31 | 后端 |
| 29 | [长时间跨系统业务怎样设计最终一致性与补偿？](../questions/i-04f2be4643cd.md) | 1 | 约 2026-10-31 | 后端 |
| 30 | [TCP为什么三次握手、通常四次挥手？](../questions/i-dd1504fde9be.md) | 1 | 约 2026-10-30 | 后端 |
| 31 | [Go的Mutex和RWMutex怎样选择，竞争与饥饿怎样影响性能？](../questions/i-d1b111da88ed.md) | 1 | 约 2026-10-30 | 后端 |
| 32 | [Go channel怎样通信、同步与关闭？](../questions/i-c3cb908a141c.md) | 1 | 约 2026-10-30 | 后端 |
| 33 | [缓存穿透、击穿和雪崩怎样区分与处理？](../questions/i-a3ce6695221a.md) | 1 | 约 2026-10-30 | 后端 |
| 34 | [Go服务CPU高或goroutine泄漏时，怎样使用pprof排查？](../questions/i-73a2bca46546.md) | 1 | 约 2026-10-30 | 后端 |
| 35 | [Redis热Key与大Key怎样发现、拆分和缓解？](../questions/i-6ca650ee7974.md) | 1 | 约 2026-10-30 | 后端 |
| 36 | [Go slice的len、cap和append怎样工作，为什么小切片会占住大数组？](../questions/i-62508c590026.md) | 1 | 约 2026-10-30 | 后端 |
| 37 | [GPU算子优化怎样定位瓶颈、估算性能上限并用Profiling验证？](../questions/i-d94b4d6ea6d6.md) | 1 | 约 2026-10-20 | AI Infra / Agent开发 / AI全栈 |
| 38 | [模型计算方案怎样权衡数据与权重切分、显存和互联通信成本？](../questions/i-5f2cb42912ca.md) | 1 | 约 2026-10-20 | AI Infra / Agent开发 / AI全栈 |
| 39 | [怎样在需求开发中使用AI编程并验证产出？](../questions/i-472dd6b1b674.md) | 1 | 约 2026-10-20 | AI Infra / Agent开发 / AI全栈 |
| 40 | [大模型服务怎样按请求长度选择数据并行与上下文并行？](../questions/i-c856416bcd80.md) | 1 | 约 2026-10-08 | AI Infra / Agent开发 / AI全栈 |
| 41 | [多轮闭环请求怎样调度Prefill与Decode以缩短整体任务完成时间？](../questions/i-5c342a36e227.md) | 1 | 约 2026-10-08 | AI Infra / Agent开发 / AI全栈 |
| 42 | [性能优化前怎样建模设定预期，并用实测与Profiling验证收益？](../questions/i-1b16efa5fbab.md) | 1 | 约 2026-09-15 | AI Infra / Agent开发 / AI全栈 |
| 43 | [工程流水线怎样定义目标、收集反馈并验证效果？](../questions/i-480ef9b92c9f.md) | 1 | 约 2026-09-01 | AI Infra / Agent开发 / AI全栈 |
| 44 | [调用链事件怎样采集、存储并控制观测开销？](../questions/i-2708e4e60030.md) | 1 | 约 2026-09-01 | AI Infra / Agent开发 / AI全栈 |
| 45 | [Agent用户反馈怎样判断有效性，并转化为可用的评测与改进数据？](../questions/i-15d555b463de.md) | 1 | 约 2026-09-01 | AI Infra / Agent开发 / AI全栈 |
| 46 | [注意力机制中的Q、K、V怎样计算与交互？](../questions/i-f168bda3b480.md) | 1 | 约 2026-05-23 | 后端 |
| 47 | [怎样选择与说明Embedding模型、向量维度和检索能力？](../questions/i-dd1e984417a1.md) | 1 | 约 2026-05-23 | 后端 |
| 48 | [Agent输出不稳定时怎样分层排查模型、检索与执行链路？](../questions/i-d0cdc99cb07d.md) | 1 | 约 2026-05-23 | 后端 |
| 49 | [怎样说明RAG项目中的工作、技术难点与解决过程？](../questions/i-d00957050f21.md) | 1 | 约 2026-05-23 | 后端 |
| 50 | [Agent怎样验证工具或MCP返回数据的可信度？](../questions/i-bfcc12bc1628.md) | 1 | 约 2026-05-23 | 后端 |
| 51 | [RAG系统的检索、生成和更新链路怎样设计？](../questions/i-8abaeb0f4bcd.md) | 1 | 约 2026-05-23 | 后端 |
| 52 | [HitRate、Recall与MRR怎样衡量检索结果？](../questions/i-8669f8016f42.md) | 1 | 约 2026-05-23 | 后端 |
| 53 | [数据清洗与结构化怎样定义流程并验证准确率？](../questions/i-7bd7f79cdc0d.md) | 1 | 约 2026-05-23 | 后端 |
| 54 | [PDF、表格和代码文档在RAG中怎样切片与设置重叠？](../questions/i-68a086966d90.md) | 1 | 约 2026-05-23 | 后端 |
| 55 | [Transformer有哪些核心模块，各自负责什么？](../questions/i-483b749be144.md) | 1 | 约 2026-05-23 | 后端 |
| 56 | [HNSW、IVF与PQ怎样在检索精度、内存和延迟间取舍？](../questions/i-482457a8bb64.md) | 1 | 约 2026-05-23 | 后端 |
| 57 | [微调训练集怎样构建、扩充并隔离验证集？](../questions/i-272a09bcdd11.md) | 1 | 约 2026-05-23 | 后端 |
| 58 | [Rerank模型怎样选型并平衡效果与推理成本？](../questions/i-0f3a00c3ab21.md) | 1 | 约 2026-05-23 | 后端 |
| 59 | [向量数据库怎样选型，分区和索引怎样确定？](../questions/i-043c2e6ad842.md) | 1 | 约 2026-05-23 | 后端 |
| 60 | [Agent落地时怎样确定工程优先级并验证真实用户价值？](../questions/i-b47078c307df.md) | 1 | 约 2026-04-07 | AI Infra / Agent开发 / AI全栈 |
| 61 | [std::string_view怎样避免复制，使用时怎样保证被引用数据的生命周期？](../questions/i-fef2b715e6ae.md) | 1 | 约 2024-10-17 | 后端 |
| 62 | [线程之间有哪些消息传递与通知协调方式？](../questions/i-b34d23876f1f.md) | 1 | 约 2024-10-17 | 后端 |
| 63 | [线程池怎样组织任务队列、工作线程与关闭流程？](../questions/i-931dfb93c962.md) | 1 | 约 2024-10-17 | 后端 |
| 64 | [固定窗口、滑动窗口、漏桶和令牌桶怎样选择？](../questions/i-0101cd0096c8.md) | 1 | 约 2024-10-17 | 后端 |
| 65 | [Socket怎样抽象网络通信，TCP服务端与客户端怎样建立收发链路？](../questions/i-df707e649c0f.md) | 1 | 约 2024-10-15 | 后端 |
| 66 | [进程间通信有哪些方式，怎样选择？](../questions/i-c0c981e92485.md) | 1 | 约 2024-10-15 | 后端 |
| 67 | [高QPS访问流怎样实时统计最近一小时Top IP并淘汰过期计数？](../questions/i-095e9e2b1ec3.md) | 1 | 约 2024-10-15 | 后端 |
| 68 | [C++三种智能指针怎样选择，是否线程安全？](../questions/i-08e2d7645d06.md) | 1 | 约 2024-10-15 | 后端 |

[返回面试目录](../README.md)
