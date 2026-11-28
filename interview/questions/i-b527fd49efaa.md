# 生产者—消费者模型怎样实现有界缓冲与等待唤醒？

## 题目

用Java有界阻塞队列实现生产消费，说明停止信号和背压。

## 题解

可以想象一个容量为 10 的队列，生产者往里放任务，消费者从里面取。如果队列里已经有 10 个任务，生产者就先等一个空位。如果空了，消费者就等有新任务。用成熟的阻塞队列，可以把这两种等待和唤醒交给队列实现。用条件变量手写时，醒来还要在循环里再检查一次条件，因为资源可能已经被别的线程抢走。

下面的例子只有一个消费者，用一个特殊值通知它退出。要是有三个消费者，就要确认每个都能收到结束信号，或用明确的队列关闭协议。消费者突然退出时，也得让上游能取消或超时，不然队列一满，生产者就会永远等。

队列只能吸收一段时间的速度差。生产一直比消费快，得限流或提高消费能力。任务需要跨进程重启恢复时，还要考虑持久化和重复投递。

```java
import java.util.concurrent.*;
public class ProducerTechGuide {
    public static void main(String[] args) throws InterruptedException {
        BlockingQueue<Integer> queue = new ArrayBlockingQueue<>(2);
        Thread consumer = new Thread(() -> {
            try {
                while (true) {
                    int value = queue.take();
                    if (value == -1) break;
                    System.out.println(value);
                }
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            }
        });
        consumer.start();
        for (int i = 0; i < 5; i++) queue.put(i);
        queue.put(-1); // 示例保留值表示结束
        consumer.join();
    }
}
```
