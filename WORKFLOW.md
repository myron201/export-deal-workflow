# 外贸成交全流程 — 阶段门槛与检查清单

## 状态机

阶段顺序固定，不许跳步：`inquiry → qualification → quotation → sample_pi → negotiation → closed_review`。
任何阶段可转入 `lost`（丢单），但必须填写丢单原因后才能关闭；`lost` 之后不许再推进。

## 每阶段必填项（脚本强制校验）

### 1 inquiry 询盘分级
- `buyer_country` 买家国家、`product_interest` 意向产品、`grade` 分级（A/B/C）、`first_reply_hours` 首回时限（小时）
- 分级规则：A=有明确规格数量+目标价或交期；B=有产品意向无细节；C=泛问价/群发询盘。A 级 4 小时内首回，B 级 24 小时，C 级模板回复不投入定制时间。

### 2 qualification 需求确认
- `spec_confirmed` 规格已确认、`quantity` 数量、`target_price` 目标价（或明确无）、`delivery_term` 贸易条款意向
- 原则：规格和数量没确认，不进入报价。确认表模板见配套仓 export-inquiry-followup。

### 3 quotation 报价策略
- `cost_breakdown_done` 成本拆解完成、`quote_valid_days` 报价有效期（天）、`tier_pricing` 是否给梯度价、`quote_approved_by_human` 报价已经人工拍板
- 原则：报价单必须带有效期和梯度（数量越大单价越低的台阶），给客户「往上走」的理由而不是只谈降价。智能体只做拆解和测算，定价人拍板——脚本校验此项为真才放行。

### 4 sample_pi 样品/PI
- `sample_status` 样品状态（none/sent/feedback_received）、`pi_payment_terms` PI 付款条款、`pi_delivery_date` PI 交期
- 原则：样品寄出必须有反馈跟进节点；PI 要素（品名规格数量单价总额付款交期）缺一不可。

### 5 negotiation 谈判异议
- `objections` 异议清单（每条含 type 与 response_strategy）、`concession_log` 让步记录（每次让步换回什么条件）
- 异议分类：price 价格 / quality 质量 / delivery 交期 / trust 信任 / competitor 竞品。原则：不无条件降价，每次让步换一个条件（数量、付款、交期、长期订单）。

### 6 closed_review 成交复盘
- `outcome` 结果（won/lost）、`review_notes` 复盘结论
- 赢单复盘：哪个节点最耗时、哪句话术起作用；丢单复盘：输在价格/规格/交期/信任哪一项，是否可挽回。

## 通用必填
- `next_action` 下一步动作、`next_action_due` 截止日期（YYYY-MM-DD）。没有下一步的单子等于已经丢了。

## 脚本校验项
1. 历史轨迹与阶段顺序一致、无跳步；2. 当前及之前各阶段必填项齐全；3. 报价阶段起 `quote_approved_by_human` 必须为 true；4. 异议条目必须有应答策略；5. 输出完整度百分比，任一硬门槛失败 exit=1。
