# SQL怎样查询成绩前五名，并正确处理同分并列？

## 题目

区分固定返回五行、名次并列和分数档位，说明窗口函数的选择。

## 题解

先确认“前五”指五行、前五个名次，还是前五种分数。口径不同，SQL结果也不同。固定取五位学生，可以按分数降序、ID升序补齐稳定顺序。

```sql
SELECT name, score FROM student
ORDER BY score DESC, id ASC
LIMIT 5;

-- MySQL8：取前五个分数档位，保留同分者。
SELECT name, score FROM (
  SELECT name, score,
         DENSE_RANK() OVER (ORDER BY score DESC) AS score_rank
  FROM student
) ranked_techguide
WHERE score_rank <= 5;
```

RANK在并列后跳过相应名次，例如1、1、3；DENSE_RANK按分数档位连续编号，例如1、1、2。ROW_NUMBER为每行给不同编号，若分数相同，窗口排序里还应补充ID等兜底键。

最终展示顺序需要外层ORDER BY明确指定。数据量大时，再按实际查询与版本核对合适索引和执行计划。
