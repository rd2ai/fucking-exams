# 三个线程怎样按顺序循环输出ABC并正确结束？

## 题目

用Java三个线程循环输出ABC三次，保证顺序并等待结束。

## 题解

用一个共享变量turn记轮次：0打印A，1打印B，2打印C。三个线程共用一把锁，把“检查轮次、打印、推进轮次”放在同一个临界区里，顺序就由共享状态决定。

#### 按一轮走一遍
假设B先拿到锁，此时turn=0，它就调用wait释放这把锁并等待。A拿到锁后打印A，把turn改成1，再notifyAll。B醒来后还要重新竞争锁，拿到锁且条件满足才打印B；C同理。每个线程重复三次，最终输出ABCABCABC。

#### 等待与结束怎样衔接
等待条件用while重查，能覆盖虚假唤醒与其他线程抢先运行。notifyAll只是通知重新检查，执行顺序仍由turn控制。主线程用join等待全部工作线程结束。

如果其中一个线程被中断，将共享取消标记设为true并唤醒其他线程。这样其他线程会一起退出，避免继续等待一个已经离开的伙伴。

```java
public class AbcTechGuide {
    private static final Object LOCK = new Object();
    private static int turn;
    private static boolean cancelled;
    static void printTechGuide(int id) {
        for (int i = 0; i < 3; i++) {
            synchronized (LOCK) {
                while (!cancelled && turn != id) {
                    try { LOCK.wait(); }
                    catch (InterruptedException e) {
                        cancelled = true;
                        LOCK.notifyAll();
                        Thread.currentThread().interrupt();
                        return;
                    }
                }
                if (cancelled) return;
                System.out.print((char) ('A' + id));
                turn = (turn + 1) % 3;
                LOCK.notifyAll();
            }
        }
    }
    public static void main(String[] args) throws InterruptedException {
        Thread[] workers = new Thread[3];
        for (int i = 0; i < 3; i++) {
            final int id = i;
            workers[i] = new Thread(() -> printTechGuide(id));
            workers[i].start();
        }
        for (Thread worker : workers) worker.join();
    }
}
```
