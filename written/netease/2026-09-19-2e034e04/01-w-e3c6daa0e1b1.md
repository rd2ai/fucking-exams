# TF-IDF 值计算

## 题目

#### 题目描述

某电商平台计划借助大语言模型改善用户的购物体验，在训练模型之前，先用传统机器学习中的 TF-IDF 方法对训练数据做一次摸底分析。TF-IDF 是信息检索与文本挖掘中常用的加权技术。

其中词频 TF 表示为「词 `w` 在某条语句中出现的次数」除以「该语句中的总词数」；逆文档频率 IDF 表示为

> `IDF=log((N)/(N_w+1)+1)`

其中 `N` 是语料库中语句的总数，`N_w` 是语料库中包含单词 `w` 的语句总数。TF-IDF 表示为 TF 与 IDF 的乘积。

注意：`log` 为自然对数，单词按空格切分且区分大小写。

#### 输入描述

输入是两个 list，各占一行，均为 Python 列表字面量，可以用 `eval` 函数还原。第一个 list 中的每个元素表示一条训练语句，每条语句里的词用空格隔开；第二个 list 长度为 `2`，第一个元素表示某条训练语句在第一个 list 中的索引，第二个元素表示该语句中的某个词汇。

语句总数 `N` 满足 `1 ≤ N ≤ 100`，每条语句包含 `1` 到 `20` 个单词，每个单词由 `1` 到 `10` 个英文字母组成；给定的索引合法，给定的词汇一定出现在该语句中。

#### 输出描述

给出在给定语句和给定 Word 下该 Word 的 TF-IDF 值，结果为 float，保留小数点后 3 位（与 `round` 函数的格式一致）。

#### 样例 1

输入

```
['An Apple orange Apple','Chinese is an banana','Chinese KongFu','Apple is not pen']
[0, 'Apple']
```

输出

```
0.424
```

样例解释：第 1 条语句中 `Apple` 的 TF-IDF 值为 `0.424`。

## 题解

### 思路

#### 同一句里的重复与跨句出现分别统计

TF看词在当前句出现几次，再除以该句总词数；文档频次Nw看有几句话包含这个词，每句话最多加1。因此每句既保留频次字典，也用词集合更新Nw。

例如“Apple Apple apple”里，Apple的TF为2/3，apple为1/3；两者区分大小写。在文档频次统计中，本句给Apple也只贡献1次。

#### 按当前题目的平滑公式计算

全库句数为N，IDF使用`ln(N/(Nw+1)+1)`，再乘该句TF。TF-IDF有多种常见定义，直接套库函数默认公式可能与这里不同。先算完整精度，最后按round要求保留3位小数并按输入词语顺序输出。

### 代码

```python
import ast
import math
import sys

input = sys.stdin.readline

# 统计包含 word 的语句条数，同一句里出现多次只算一次
def count_docs(docs, word):
    count = 0
    for words in docs:
        # 先转集合再判断成员，一句里出现几次都只记 1
        if word in set(words):
            count += 1
    return count

# 计算 word 在第 idx 条语句中的 TF-IDF 值
def tf_idf(sentences, idx, word):
    # 按空格切词，比较时区分大小写，apple 与 Apple 是两个词
    docs = [sentence.split() for sentence in sentences]
    n = len(docs)

    # TF：目标句中该词的出现次数 / 目标句的词数
    target = docs[idx]
    tf = target.count(word) / len(target)

    # IDF：分母 +1 做平滑，外层再 +1 保证对数的真数大于 1、结果为正
    nw = count_docs(docs, word)
    idf = math.log(n / (nw + 1) + 1)
    return tf * idf

def solveTechGuide():
    # 两行输入都是 Python 列表字面量，用 literal_eval 安全还原
    sentences = ast.literal_eval(input())
    query = ast.literal_eval(input())
    idx, word = int(query[0]), query[1]
    # 输出与 round(x, 3) 的格式一致，例如 0.424、0.5
    print(round(tf_idf(sentences, idx, word), 3))

if __name__ == "__main__":
    solveTechGuide()
```

### 复杂度

时间复杂度O(L)，L为全部语句总词数。切词、词频和文档频次统计中，每个词只处理常数次。

空间复杂度：`O(L)`，存放切分后的词列表与用于判重的集合。
