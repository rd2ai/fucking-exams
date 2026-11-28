# Redis Lua扣库存时，条件校验与直接DECR有什么区别？

## 题目

比较Redis直接递减与Lua中先校验再扣减，并说明库存、幂等和集群约束。

## 题解

Redis单条`DECR`或`DECRBY`是原子的，但它只负责递减数值，库存为零时继续调用仍会得到负数。业务希望“余量足够才扣减”，需要把判断和更新合在一起，避免两个请求都依据旧余量通过检查。

```lua
local quantity = tonumber(ARGV[1])
if not quantity or quantity <= 0 or quantity % 1 ~= 0 then
    return -2
end
local stock = tonumber(redis.call('GET', KEYS[1]) or '0')
if not stock then return -2 end
if stock < quantity then return -1 end
return redis.call('DECRBY', KEYS[1], quantity)
```
示例假设库存键保存合法整数。脚本执行期间，判断与扣减不会被其他命令插入；这里的条件扣减可以用“比较后更新”解释，严格的CAS还可能要求比较特定旧值或版本号。

重试幂等另外设计，同一订单重复执行脚本仍可能多扣。把请求记录和库存更新结合时，还要满足Redis Cluster的同槽等限制；持久化、订单失败释放与对账也要纳入完整库存方案。
