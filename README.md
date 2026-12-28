# export-deal-workflow — 外贸成交全流程

把一条外贸询盘从「有人问价」推进到「成交复盘」的完整流水线：六个阶段、每阶段有进入门槛和退出检查，智能体负责起草、核价准备和跟进提醒，**报价与承诺永远由人拍板**。

> 本仓方法论来自作者自己的外贸实操（询盘推进节点、需求确认、报价前核价），为原创整理；不包含任何第三方技能包内容，不含真实客户、报价或订单数据，示例全部虚构。

## 解决什么问题

外贸跟单最常见的死法不是产品不行，是流程漏气：需求没确认就报价、报价没留有效期、样品寄了没人跟、异议来了只会降价、成交了不复盘下一单从零开始。本仓把每一处漏气点变成阶段门槛：上一阶段的必填项没齐，状态检查脚本直接拦截，不许跳步。

## 流程（文字版）

```
[1 询盘分级] → [2 需求确认] → [3 报价策略] → [4 样品/PI] → [5 谈判异议] → [6 成交复盘]
     │              │              │              │              │              │
  A/B/C分级      规格/数量/     成本拆解+      样品反馈闭环    异议分类应答    赢单/丢单
  响应时限       目标价/交期    有效期+梯度价   PI要素齐全      让步换条件      原因入库
```

每阶段的进入条件、必填字段、检查清单、智能体分工见 [WORKFLOW.md](WORKFLOW.md)；英文话术框架见 [templates/](templates/)；状态机校验脚本见 [scripts/deal_state_check.py](scripts/deal_state_check.py)。

## 智能体分工（人机边界）

| 环节 | 智能体做 | 人做 |
|---|---|---|
| 询盘分级 | 按规则打分、起草首回 | 确认分级、决定投入 |
| 需求确认 | 生成确认表、追问清单 | 与客户沟通确认 |
| 报价 | 成本拆解表、梯度价测算、报价单起草 | **定价拍板、承诺交期** |
| 样品/PI | PI 要素核对、跟进提醒 | 签字、收款确认 |
| 谈判 | 异议应答草稿、让步方案测算 | **让步决策** |
| 复盘 | 汇总节点耗时与丢单原因 | 判断打法调整 |

## 实测证据

虚构示例单 [examples/fictional-deal.json](examples/fictional-deal.json)（推进到谈判阶段）跑状态检查：

```
$ python3 scripts/deal_state_check.py examples/fictional-deal.json
阶段: negotiation（第5/6阶段） 完整度: 100%
✓ 历史轨迹无跳步
✓ 各阶段必填项齐全
✓ 报价已经人工拍板
结果: PASS
```

故意删掉「报价人工拍板」和 PI 付款条款的坏示例会被拦截并逐项报出（exit=1），见 WORKFLOW.md 的门槛说明。

## 配套仓库

- [export-inquiry-followup](https://github.com/myron201/export-inquiry-followup) — 询盘推进节点表与需求确认表（本流程的表格层）
- [enterprise-ai-delivery-playbook](https://github.com/myron201/enterprise-ai-delivery-playbook) — 把这条流程交付给企业客户的方法
- [enterprise-ai-checklist](https://github.com/myron201/enterprise-ai-checklist) — 企业上 AI 前的自检清单

## 联系方式

邮箱：myron618@gmail.com

## 权利说明

保留所有权利（All rights reserved）。可阅读、学习、引用结构；商用复制或二次分发请先联系作者。
