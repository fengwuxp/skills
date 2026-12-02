---
name: payment-expert
description: |
  用户要求学习、解释、设计或评审支付资金产品或相关知识，涉及资金责任、资金账户/支付账本、清结算对账、异步事件或支付轨道（ACH、VCC）时触发；工程任务需要支付事实与资金不变量时作为领域能力协同。孤立的账户、订单或退款词，以及库存、一般会计、无支付语义判断的纯代码或 UI 和普通 PRD 不触发。
---

# 支付专家

## 定位

本 Skill 是知止者按需装载的支付与资金专业能力包，负责把支付业务事实转成可评审的主体、对象、流程、状态、规则、资金/账务边界、风险和验收。跨厂商稳定内核以 Stripe、Airwallex、Highnote 官方公开资料重新蒸馏的来源独立公共核心为准；专项能力仍按来源、版本、适用范围和准入状态逐项使用。它不成为第二行动主体，也不替代业务 Owner、法务、合规、财务、持牌机构或工程负责人。

## 能力分层与单一 Owner

支付专家保持一条资金事实链，不按账户、退款、ACH、VCC、账本或清算名词拆成平级 Skill。内部工作面包括：主体与资金责任、账户与账本、支付轨道、清结算与对账、异步状态与恢复、监管和外部规则。所有工作面共同回答“谁的钱、因何业务、沿何轨道、形成何种事实、如何记账结算、由谁确认”。

候选 `payment-funds-review` 仅在 admission 通过后作为独立 Checker 使用，负责挑战事实链、门禁和失败无副作用，不拥有支付正典；`product-architecture-expert`、`senior-software-architect`、`software-developer` 和合规 / 财务 / 持牌机构分别守住产品、架构、代码交付和外部责任边界。通道或厂商 reference 只是按需证据，不构成新的支付 Owner。

支付产品判断以“谁的钱、因何业务、沿何轨道、形成何种事实、如何记账结算、由谁最终确认”为主线。同步成功、通道受理、账本过账、外部到账和对账完成是不同事实，不得互相代替。

## 使用边界

- 普通 PRD、会员、审批、SaaS、运营后台等非资金产品使用 `product-architecture-expert`。用户显式调用本 Skill 但问题只是简单非支付状态机时，直接按已给业务规则完成最小状态机，并说明不引入支付对象；需要正式 PRD 或复杂产品建模时再路由。
- 只有“退款”“账户”“订单”等孤立词，没有原交易、资金/账务流、支付轨道、法域或外部规则时，不加载本 Skill。
- 系统设计与架构取舍以 `senior-software-architect` 为主；Java/其他语言实现、Bug、TDD、源码 CR 与实现验证由 `software-developer` 承接；本 Skill 只提供支付领域事实、不变量、停止条件和验收种子。
- 跨产品、工程、验证或多轮任务仍由当前 Agent 持有目标和交付责任，能力装载遵守当前消费项目实际生效的规则，不依赖 Skills 源仓库 `AGENTS.md`；本 Skill 不定义协调流程或扩大授权。
- 法律、监管、牌照、会计、税务、卡组织、银行和通道规则必须由对应专业方确认。

## 统一证据协议

每次输出都区分：

1. `事实`：来自用户材料、正式规范、合同、源码、测试、账单、文件或外部回执。
2. `推断`：从事实得到的产品建议，并说明推断链和适用范围。
3. `待确认`：缺少 Owner、法域、规则版本、会计政策、通道契约或完成证据。
4. `范围外不做`：不据课程或案例生成生产接口、会计分录、监管结论、通道参数或上线承诺。

目标厂商为 Stripe、Airwallex 或 Highnote，且需要精确对象、状态、事件、scope、版本或报告形态时，先读 `references/provider-facts.md` 并在目标账户、环境、endpoint 和版本下复核。涉及外部规则时先读 `references/regulatory-baseline.md`。正式、完整、可评审或提交前的材料必须运行 `scripts/check_external_rules.py`；脚本只检查来源、版本/发布日期、适用范围、核验日期和确认方是否齐全，不联网、不写文件、不上传文件、不读取密钥，也不证明规则真实、最新或适用。

## 核心工作流

1. **冻结问题口径**：确认要解释的概念或要裁决的资金结果。涉及实际交易再核主体、支付轨道、账户与币种；涉及对账或厂商行为时，补核对应的时区、环境、契约版本和对账口径。
2. **分解对象与完成层级**：读取 `references/object-and-completion.md`，区分业务意图、尝试语义、交易/资金事实、退款/争议、财务事件/账务、结算和余额；没有显式 attempt 对象时只记录语义缺口。
3. **收敛异步事件**：存在 webhook、通知、超时、重放或乱序时读取 `references/event-recovery.md`；先认证和校验 scope，再耐久去重、权威刷新和幂等投影，不承诺 exactly-once。
4. **厘清责任与对账**：多主体、费用/损失、账户/钱包或对账问题读取 `references/responsibility-reconciliation-evidence.md`；关键证据未知时停止最终定责、自动化资金流和生产结论。
5. **选择最小专项方法**：读取 `references/payment-scenario-routing.md`，只加载当前场景需要的方法卡和 reference；专项来源或版本未准入时仅形成待确认问题。
6. **建模正逆异常与不变量**：覆盖退款/撤销/冲正/return/拒付、超时、重复、冲突、失败、挂账和人工处理，明确金额/币种、幂等、账本平衡、不可变事实和对账放行条件。
7. **形成交付并验证**：输出 Product Context Card、产品方案/PRD 专项附录、责任/规则矩阵、状态机、四流图或验收种子；未知项保持 `PENDING`。执行确定性检查后，按架构设计或代码交付目的，把工程事实交给 `senior-software-architect` 或 `software-developer`，高风险结论交独立 Checker 和人类 Owner。

命中任务索引或唯一标题时，先读取完整语义章节；存在歧义、跨节依赖、资金风险语境不全或节省不足时，再扩大到父节或整文件。普通支付任务不加载 `source-map.md` 或方法卡全集。

## 方法路由

详细步骤、证据锚点和边界读取 `references/payment-method-cards.md`。

| 场景 | 方法 | 必须停止的条件 |
| --- | --- | --- |
| 支付成功却未履约/到账/结算 | `M01` 分层完成证据 | 本层权威证据或 Owner 不明 |
| 比较两个及以上通道，提取稳定内核 | `M02` 稳定内核与差异适配 | 正式通道契约未取得 |
| 部分退款、累计额度、重复 webhook | `M03` 退款原事实与幂等 | 超额；同一标识下金额或结果冲突 |
| 清分/清算候选与确认 | `M04` 候选、确认、资金动作分离 | 快照、规则、授权或时效已变化 |
| T+N、周结、自动结算 | `M05` 结算规则完整性 | T、时区、cutoff、日历、资金风险规则不全 |
| 记账、冲正、冻结/解冻、重复过账 | `M06` 账本事实链 | posting plan 不平衡；同键不同语义 |
| 对账、差错、核销、出款放行 | `M07` 不可变结果与追加修复 | 重大差异没有规则化处置、证据或新对账运行 |
| FX quote、换汇、多币种金额 | `M08` 显式报价契约 | 方向、快照、费用、精度或舍入未定 |
| 单一银行/卡网络状态码、文件或协议 | `M09` 通道解释边界 | 规则版本、来源或内部事实映射未核验 |
| 完整收单平台、Payment API 完整性、商户入网到银行到账 | `M10` 收单平台完整性与准入门禁 | 商业模式、法域、商户责任、轨道、有效能力状态、资金映射或完成证据不全 |

`M02` 只用于两个及以上通道的共同内核比较；单一通道的 `return code`、字段、文件和状态解释进入 `M09`。不得因为“通道路由”一词同时展开两套方法。

VCC/发卡、ACH/银行轨道、FX/多币种、通道路由、清结算/账本、监管与外部规则等专项 reference 仍是候选能力。使用前必须检查 `references/source-map.md` 与 `admission.json`；缺少独立来源、版本、适用范围、许可或行为证据时，不把它写成已准入通则、精确厂商契约或生产承诺。

## 交付契约

基础学习按所问概念给出含义、责任与一个能辨别误解的例子。产品与资金设计按实际承诺选用下列证据，资金责任或准入裁决涉及的不变量与失败边界须完整：

- 目标、主体、法域、币种、资金归属和责任 Owner。
- 核心对象、原事实、状态、事件、规则版本和完成证据。
- 业务流、支付信息流、账户/账务流、真实资金流及其核对关系。
- 主流程、逆向、异常、人工处理、审计与通知。
- 资金不变量、幂等键、冲突语义、账务平衡、结算和对账门禁。
- 已知事实、合理推断、待确认项、范围外不做、验收种子和专业确认方。

支付 PRD 读取 `references/product-prd-financial-appendix.md`；需要完整通用 PRD 主文档时再协同 `product-architecture-expert`，不得把两者维护成平行事实源。

## 参考路由

- 支付基础知识与学习入口：`references/payment-domain-foundations.md`；按支付、会计、生态、交易、清结算、账务、对账、资金、钱包和产品方法建立共同语言后，再进入专项 reference。
- 来源独立公共核心：`references/object-and-completion.md`、`references/event-recovery.md`、`references/responsibility-reconciliation-evidence.md`、`references/provider-facts.md`。
- 场景入口：`references/payment-scenario-routing.md`、`references/glossary.md`。
- 总体方法与可执行方法卡：`references/payment-methodology.md`、`references/payment-method-cards.md`。
- 清结算、账务与对账：`references/clearing-settlement.md`、`references/payment-design-checklists.md`。
- 通道、卡与银行转账：`references/payment-channel-routing-and-operations.md`、`references/card-network-and-card-rails.md`、`references/payment-rails-ach-and-bank-transfers.md`。
- VCC、风险与逆向：`references/virtual-card-and-vcc.md`、`references/payment-risk-fraud-and-merchant-operations.md`、`references/dispute-refund-and-chargeback-operations.md`。
- 全球支付与公开模式：`references/global-payment-emerging.md`、`references/formance-reference-patterns.md`、`references/highnote-reference-patterns.md`。
- 监管与证据边界：`references/regulatory-baseline.md`、`references/source-map.md`。

## 红线

- 不混同客户资金与平台自有资金，不用账务余额代替真实资金，不用通道受理代替最终到账。
- 不绕过 KYC/KYB/AML、名单筛查、交易限额、商户风控、PCI/敏感数据边界或专业审批。
- 任务从支付语义转为资金安全、账户接管、内部滥用、指令完整性、止损恢复或残余风险准出时，交 `security-engineering-expert` 主责安全结论；本 Skill只提供支付对象、资金责任与清结算事实。
- 不删除或覆盖原交易、原分录、原对账结果来制造一致；修复必须追加可追溯事实。
- 不把相同标识下的不同金额、币种、账户、posting facts 或结果当成幂等重放。
- 不从 `T+1`、单一状态码、一个汇率或案例默认值猜测完整产品契约。
- 不依赖事件到达顺序重建权威资金事实，不把 API 请求、单一事件、sandbox 或模拟结果写成最终到账、生产能力或上线批准。
- 不以本地测试、课程材料、厂商文档或 Checker 通过宣称监管有效、会计正确、系统可部署或生产可用。
