# fridge-to-table-weekly-plan 输出模板

## 输出总结构
- **这周规划重点**：{{planning_focus}}
- **最该优先消耗的食材**：{{priority_ingredient}}

#### A. 现状判断
- 家庭人数：{{members}}
- 现有食材特点：{{inventory_traits}}
- 时间预算：{{time_budget}}
- 饮食限制：{{diet_limits}}
- 置信度：{{confidence}}

#### B. 一周用餐计划
- 周一：{{mon}}
- 周二：{{tue}}
- 周三：{{wed}}
- 周四：{{thu}}
- 周五：{{fri}}
- 周六：{{sat}}
- 周日：{{sun}}

#### C. 食材消耗顺序
- 先吃：{{use_first}}
- 中段安排：{{mid_use}}
- 可留后段：{{later_use}}

#### D. 补货清单
- 必买：{{must_buy}}
- 可选：{{optional_buy}}
- 不建议买：{{avoid_buy}}

#### E. 执行提醒
- 哪天适合一锅多做：{{batch_day}}
- 哪天适合清库存：{{clear_day}}
- 哪天适合简单收口：{{easy_day}}

## 低置信度提示
- 你给的食材信息还不完整，我先按“优先清库存 + 控制采购”给你一个保守版本。
- 下面计划更适合作为基础周计划，等你补充冰箱清单后我可以再细化。

## 边界提示
- 我可以帮你做家常周计划和食材消耗安排，但不能替代专业营养师或医疗饮食方案。
- 如果你对食材新鲜度有疑问，优先按食品安全处理，不建议勉强使用。
