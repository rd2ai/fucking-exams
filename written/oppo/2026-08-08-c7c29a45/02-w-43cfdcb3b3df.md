# 各渠道活跃设备数与行为记录数

## 题目

#### 题目描述

某智能终端业务使用设备行为日志表 `c21_oppo_device_event_log` 记录各渠道的每日设备行为。

请统计 `2026-09-01` 各渠道的活跃设备数和行为记录数，并满足以下要求：

1. 只统计 `ACTIVE`、`APP_OPEN`、`PAY` 三种行为，其他行为不计入
2. 活跃设备数为不同设备的数量
3. 行为记录数为符合条件的日志总条数
4. 只输出活跃设备数不少于 2 的渠道
5. 返回字段依次为 `channel`、`active_device_count`、`event_count`
6. 先按 `active_device_count` 降序，再按 `event_count` 降序，若仍相同则按 `channel` 升序

#### 表结构

`c21_oppo_device_event_log`：

- `event_id INT`：行为记录 ID，主键
- `event_date DATE`：行为日期
- `channel VARCHAR(20)`：渠道名称
- `device_id INT`：设备 ID
- `event_type VARCHAR(20)`：行为类型，可能取 `ACTIVE`、`APP_OPEN`、`PAY`、`HEARTBEAT`

#### 样例

输入

```sql
CREATE TABLE c21_oppo_device_event_log (
    event_id INT PRIMARY KEY,
    event_date DATE NOT NULL,
    channel VARCHAR(20) NOT NULL,
    device_id INT NOT NULL,
    event_type VARCHAR(20) NOT NULL
);

INSERT INTO c21_oppo_device_event_log VALUES
(1,  '2026-09-01', 'official_web', 401, 'ACTIVE'),
(2,  '2026-09-01', 'official_web', 401, 'PAY'),
(3,  '2026-09-01', 'official_web', 402, 'APP_OPEN'),
(4,  '2026-09-01', 'oem',          301, 'ACTIVE'),
(5,  '2026-09-01', 'oem',          301, 'APP_OPEN'),
(6,  '2026-09-01', 'oem',          302, 'ACTIVE'),
(7,  '2026-09-01', 'ad_feed',      201, 'ACTIVE'),
(8,  '2026-09-01', 'ad_feed',      201, 'APP_OPEN'),
(9,  '2026-09-01', 'ad_feed',      202, 'ACTIVE'),
(10, '2026-09-01', 'ad_feed',      202, 'PAY'),
(11, '2026-09-01', 'app_store',    101, 'ACTIVE'),
(12, '2026-09-01', 'app_store',    101, 'APP_OPEN'),
(13, '2026-09-01', 'app_store',    101, 'PAY'),
(14, '2026-09-01', 'app_store',    102, 'ACTIVE'),
(15, '2026-09-01', 'app_store',    102, 'APP_OPEN'),
(16, '2026-09-01', 'app_store',    103, 'ACTIVE'),
(17, '2026-09-01', 'app_store',    103, 'HEARTBEAT'),
(18, '2026-09-01', 'preinstall',   501, 'ACTIVE'),
(19, '2026-09-01', 'preinstall',   501, 'APP_OPEN'),
(20, '2026-09-01', 'preinstall',   502, 'HEARTBEAT'),
(21, '2026-09-02', 'app_store',    104, 'ACTIVE'),
(22, '2026-08-31', 'ad_feed',      203, 'ACTIVE');
```

输出

```
channel      | active_device_count | event_count
app_store    | 3                   | 6
ad_feed      | 2                   | 4
oem          | 2                   | 3
official_web | 2                   | 3
```

## 题解

### 思路
先在WHERE里筛选指定日期和行为类型，心跳及其他日期记录在聚合前排除。接着按渠道分组，COUNT(DISTINCT device_id)统计不同设备数，COUNT(*)统计保留下来的行为记录数。

同一设备可能产生多条日志，所以两种计数各有用途。“设备数不少于2”属于分组后的条件，放到HAVING中。最后依次按设备数降序、记录数降序、渠道名升序排列。

### 代码
```sql
CREATE TABLE c21_oppo_device_event_log (
    event_id INT PRIMARY KEY,
    event_date DATE NOT NULL,
    channel VARCHAR(20) NOT NULL,
    device_id INT NOT NULL,
    event_type VARCHAR(20) NOT NULL
);

INSERT INTO c21_oppo_device_event_log VALUES
(1,  '2026-09-01', 'official_web', 401, 'ACTIVE'),
(2,  '2026-09-01', 'official_web', 401, 'PAY'),
(3,  '2026-09-01', 'official_web', 402, 'APP_OPEN'),
(4,  '2026-09-01', 'oem',          301, 'ACTIVE'),
(5,  '2026-09-01', 'oem',          301, 'APP_OPEN'),
(6,  '2026-09-01', 'oem',          302, 'ACTIVE'),
(7,  '2026-09-01', 'ad_feed',      201, 'ACTIVE'),
(8,  '2026-09-01', 'ad_feed',      201, 'APP_OPEN'),
(9,  '2026-09-01', 'ad_feed',      202, 'ACTIVE'),
(10, '2026-09-01', 'ad_feed',      202, 'PAY'),
(11, '2026-09-01', 'app_store',    101, 'ACTIVE'),
(12, '2026-09-01', 'app_store',    101, 'APP_OPEN'),
(13, '2026-09-01', 'app_store',    101, 'PAY'),
(14, '2026-09-01', 'app_store',    102, 'ACTIVE'),
(15, '2026-09-01', 'app_store',    102, 'APP_OPEN'),
(16, '2026-09-01', 'app_store',    103, 'ACTIVE'),
(17, '2026-09-01', 'app_store',    103, 'HEARTBEAT'),
(18, '2026-09-01', 'preinstall',   501, 'ACTIVE'),
(19, '2026-09-01', 'preinstall',   501, 'APP_OPEN'),
(20, '2026-09-01', 'preinstall',   502, 'HEARTBEAT'),
(21, '2026-09-02', 'app_store',    104, 'ACTIVE'),
(22, '2026-08-31', 'ad_feed',      203, 'ACTIVE');
```

```sql
SELECT
    channel,
    COUNT(DISTINCT device_id) AS active_device_count,
    COUNT(*) AS event_count
FROM c21_oppo_device_event_log
WHERE event_date = '2026-09-01'
  AND event_type IN ('ACTIVE', 'APP_OPEN', 'PAY')
GROUP BY channel
HAVING COUNT(DISTINCT device_id) >= 2
ORDER BY
    active_device_count DESC,
    event_count DESC,
    channel ASC;
```

### 复杂度
时间复杂度：在没有可用索引时为 `O(n)` 的日志扫描，分组与去重还会产生与各渠道设备集合规模相关的哈希或排序开销。

空间复杂度：最坏为 `O(n)`，用于维护分组结果和各渠道的去重设备集合。
