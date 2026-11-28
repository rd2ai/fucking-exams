# synchronized和ReentrantLock怎样选择？

## 题目

比较synchronized与ReentrantLock的获取、释放和等待能力，说明怎样按实际业务选型。

## 题解

普通互斥用synchronized通常更简洁，需要超时获取、中断等待或多个条件队列时，ReentrantLock提供更细的控制。两者选择的起点是业务需要怎样等待和释放资源。

|能力|synchronized|ReentrantLock|
|---|---|---|
|释放|离开同步块自动释放|显式unlock，通常放finally|
|获取方式|等待监视器|可阻塞、限时、可中断|
|条件队列|对象监视器的wait/notify|可创建多个Condition|
|公平选择|不提供公平选项|可配置公平策略|

#### 锁住的对象决定谁互斥
两个线程使用同一个锁对象，就要竞争同一份进入资格；使用两个独立对象，则各有各的监视器。静态同步方法通常关联类对象，实例同步方法关联当前实例。把这一点讲清楚，才能判断两个方法是否真的互斥。

#### 显式锁为什么放在finally释放
ReentrantLock允许把获取、超时、条件等待分开组织，相应地要由代码管理释放。通常先成功`lock`，再进入`try`，在`finally`中`unlock`。使用`tryLock`时，仅在获取成功的分支释放。

```java
Lock lockTechGuide = new ReentrantLock();
lockTechGuide.lock();
try {
    // 只放必须互斥的状态修改，避免慢I/O
    updateSharedState();
} finally {
    lockTechGuide.unlock();
}
```

现代JVM对监视器有很多优化。公平锁、非公平锁及不同负载下的性能，需要结合JDK版本与实际竞争测量；功能需求通常比历史微基准更适合作为选型依据。

#### 一个锁配多个条件队列
生产者消费者有“未满”和“非空”两个条件，ReentrantLock可以建立不同Condition，把等待空间与唤醒目标分开。线程await前持锁，等待时释放锁，醒来再竞争并重查条件。选择这一能力的理由，是等待协议更清楚，而非单看锁名字。

#### 条件等待为什么用while

消费者被唤醒时，队列里的数据可能已经被其他消费者取走，也可能出现虚假唤醒。重新拿到锁后先检查“队列非空”，满足才消费；条件仍不满足就继续等。这条规则同样适用于wait与Condition.await。
