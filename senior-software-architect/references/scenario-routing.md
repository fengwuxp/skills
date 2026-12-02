# 架构场景识别与方案路由

本文用于在处理架构、评审、编码、生产变更和技术治理任务前，快速判断应读取哪些 reference、输出什么产物、守住哪些红线。它是知识路由，不是组织流程审批，也不是生产变更授权。识别到局部实现、调试、测试或源码CR时转入 `../../software-developer/SKILL.md`，本表保留这些入口仅用于兼容显式架构师调用；纯架构任务不要求开发包。

## 使用时机

- 任务入口或组合风险尚不明确，需要在任务类型、技术栈和目标产物之间选择参考。
- 不确定应读取 `architecture.md`、`../../software-developer/references/testing.md`、`../../software-developer/references/debugging-diagnosis.md`、`production-readiness.md` 还是其他专项 reference。
- 需要做触发路径自检、模拟验收或防止一次性加载过多 reference。

## 不适用场景

- 用户只问单个 reference 内的具体规则，且入口已经明确。
- 项目本地 `AGENTS.md`、OpenSpec、Harness Plan 或代码上下文已经给出更具体的执行路径。

## 读取后必须产出

- 选出当前任务所需的最小 reference 与适用红线；任务明确后可直读已定位的细分 reference，不补读父索引。
- 对用户只报告会影响行动的判断或缺口，不另交路由卡，也不逐项解释未加载哪些文档。

## 需要继续读取的 reference

- 按“快速路由表”和“组合场景处理”选择；不要为了完整性继续读取所有 reference。
- 图形化架构交付读 `diagram-output.md`，再按任务风险选择架构、系分、生产、迁移、安全或 AI 协作专项 reference。

## 按任务读取索引

| 任务 | 优先读取 | 跳过 |
| --- | --- | --- |
| 任务初判和 reference 选择 | `使用顺序`、`快速路由表` | 不一次性加载所有 reference |
| 代码修改、Review 或 Java/Spring 约规 | `快速路由表` 中 Java/Spring、Review、架构坏味、改代码行，再读项目本地规范、`wind-coding-conventions` 的通用 Java 层、`../../software-developer/references/coding-review-deep-dive.md`、`../../software-developer/references/workflow.md` | 没有 Wind 证据时不加载 Wind 专项；非 Java 项目不加载 Java 约规 |
| Bug、异常、测试失败或生产现象 | `快速路由表` 中 Bug、生产现象行，`组合场景处理` 中 Bug/TDD、生产现象组合 | 不跳过复现和证据闭环直接重构 |
| 写测试、补测试或 TDD | `快速路由表` 中测试行，`组合场景处理` 中 DDD/分层架构 + 测试行，再读 `../../software-developer/references/testing.md` | 不以内部实现细节作为测试通过条件 |
| 图形化、系分、ADR 或生产变更 | `快速路由表` 中图形、系分、选型、上线行，再读对应专项 reference | 不用图或 ADR 掩盖缺少验证的设计 |
| 非标工程问题 / 无标准答案问题 | `快速路由表` 中非标工程问题行，再读 `architecture.md` 的“1.3 非标工程问题” | 不把复杂问题拆成机械执行清单 |
| 系统反馈、政策阻力、战略前瞻或 Backcasting | `快速路由表` 中系统干预行，再读 `system-intervention-and-backcasting.md` | 根因已定位的线性局部 Bug 不加载系统干预 reference |
| 外部依赖 | `快速路由表` 中外部 API 行，`external-knowledge-verification.md` 的外部知识时效性门禁 | 不凭模型记忆处理时效性外部规则，不因外部依赖加载 AI 编排 |
| IDE 语义阅读、重构、诊断或运行反馈 | `../../software-developer/references/ide-assisted-coding.md`，代码交付仍按 `../../software-developer/references/workflow.md` | 不以工具可用扩大项目、写入或执行授权 |
| 已采用 AI 协作或多 Agent 推进 | `快速路由表` 中 AI 编码协作行；真实恢复、跨责任人交接或已获准的多 Agent/Wave 编排才读 `ai-large-project-orchestration.md` 对应章节 | 不因中大型项目、多文件或长任务自动增加编排，不照搬外部工作流命令 |

## 使用顺序

1. **识别任务类型**：Review、系分、架构方案、技术选型、Bug 修复、调试诊断、根因分析、写测试、补测试、加测试、按 TDD 推进、测试选择、测试分层、生产变更、代码修改、遗留系统改造、AI 编码协作、AI 输出审查。
2. **识别技术栈**：Java/Spring、Go、Node.js/TypeScript、Python、Rust、前端、数据工程或混合技术栈。
3. **识别风险等级**：是否涉及资金、权限、租户、敏感数据、公共契约、数据库、异步消息、生产发布、外部依赖或不可逆操作。
4. **识别目标产物**：代码修改、Review 结论、系分文档、ADR、迁移计划、上线检查、回滚方案或测试计划。
5. **选择最小参考集**：只加载当前任务需要的 reference；不为了显得完整一次性加载所有文档。

架构与接口设计、接口与方法写回前、代码 CR 或架构审查，均先读取 `project-governance-service-api-modeling.md` 的“能力价值与架构裁决”；涉及契约或实现边界时同读其“契约与实现对齐”。快速编码、局部方法调整和只读审查同样适用。它是下表各入口共用的判断，不需要额外的专项评审请求；只在本轮设计、编码或审查范围内执行。

## 快速路由表

| 场景 | 必读参考 | 输出重点 |
| --- | --- | --- |
| 通用架构设计 / 架构审查 | `architecture.md`、`project-governance-service-api-modeling.md`、`review-and-output-templates.md` | 背景、目标、非目标、能力价值、职责、边界、数据、可靠性、安全、验证、发布和取舍。 |
| 非标工程问题 / 无标准答案 / 跨模块跨团队 / 复杂遗留问题 / AI 编码失控 | `architecture.md`、`adr-and-tradeoff.md`；实际实现或运行验证时装载软件开发能力，涉及测试时加读 `../../software-developer/references/testing.md`，涉及生产时加读 `production-readiness.md` | 先输出非标工程问题卡：问题机制、影响面、证据、关键不确定性、候选方案、最小可逆实验、验证命令、决策标准和停止条件；不直接进入大范围改造。 |
| 症状反复 / 多主体反馈 / 政策阻力 / 时间延迟 / 战略前瞻 / Backcasting | `system-intervention-and-backcasting.md`；进入编码或生产动作时再加读 `../../software-developer/references/testing.md`、`../../software-developer/references/workflow.md` 或 `production-readiness.md` | 输出待验证的反馈模型或回溯路径，以及一个有 Owner、观察窗口、成功 / 失败信号、停止和回退的最小可逆干预；线性局部 Bug 直接走 Bug 修复。 |
| PRD/产品方案/AI Native 产品上下文到系统设计 / 业务驱动架构 | `product-design.md`、`architecture.md`、`system-analysis-design.md`；AI Native 端到端产品到研发流程按 `../SKILL.md` 的决策与证据要求核对任务契约，已有知止者编排结论时消费其有效事实，产品侧缺口回 `产品架构专家` 的 `ai-native-product-context.md`；实际展开 TDD 或可执行测试计划时装载软件开发能力并读 `../../software-developer/references/testing.md`，仅消费验收种子不加载开发包 | 先校准产品目标、核心业务用例、对象状态、规则矩阵、验收场景和风险 owner；架构师消费已确认的 Hardened Candidate、AI Native 交接结论或等价用户与项目事实，再把业务 driver 转成服务/模块边界、质量属性场景、接口、数据、测试、监控、发布和取舍；需要 TDD 时输出业务驱动验证到测试资产映射。 |
| 支付/资金/账本/清结算/对账系统设计、代码、测试或生产变更 | 系统设计读 `product-design.md`、`architecture.md`、`system-analysis-design.md`；实际实现或测试时装载软件开发能力，测试规则读 `../../software-developer/references/testing.md`；生产风险读 `production-readiness.md`；领域事实、不变量和停止条件消费 `payment-expert` | 架构师负责系统与契约设计，软件开发者负责实现与测试；不得用工程默认值补支付 Owner、法域、原事实、金额口径、幂等冲突、账本平衡、结算或对账规则。 |
| 架构图 / 流程图 / 时序图 / 状态机 / ER 图 / 类图 / 部署图 / 迁移图 / 可视化产物 | `diagram-output.md`，按场景再读 `architecture.md`、`system-analysis-design.md`、`production-readiness.md` 或专项 reference | 图形目标、图形类型、工程落点、默认 SVG 输出、验证动作和剩余风险；Mermaid/Markdown 草图、PNG/PDF/截图等其他格式需用户明确提出。 |
| 陌生代码库接手 / 项目现状分析 / 跨语言方案或非 Java 项目 | `language-agnostic-architecture.md`；实际编码或运行验证时装载软件开发能力 | 先做项目清单、技术指纹、入口路径、目录语义、配置、测试、数据和运行链路侦察，再迁移通用原则，不强套 Java/Spring 规则。 |
| 纯 Java/Wind 约规检查 | 不触发本 Skill；交给 `wind-coding-conventions` | 纯 Java/Wind 约规检查不触发本 Skill，也不把规则清单升级成源码 CR。 |
| 普通 Java 源码任务：设计、CR、TDD、修复或验证 | 项目本地规范、`wind-coding-conventions` 的 `java-coding-conventions.md`、`../../software-developer/references/coding-review-deep-dive.md`、`../../software-developer/references/workflow.md` | 由软件开发者主责，统一消费通用 Java 规则；没有 Wind 高置信度信号时不加载 Wind 专项。 |
| 快速编码 / 仅编码 / 测试最后补 / 小范围代码调整 | `../../software-developer/references/workflow.md` 的“快速编码模式”与项目本地规范；Java 项目按普通 Java 源码任务加载通用规则 | 目标和行为明确、修改局部可逆、没有未决业务或高风险边界时默认编码先行，最后集中补测试、验证和 CR；不展开 OpenSpec、Harness、Goal、Worker 或工程执行 Loop，不把测试后置解释为测试可选。 |
| Wind 源码任务 | 先按普通 Java 源码任务加载通用层；存在 Wind 高置信度信号时再读取 `wind-coding-conventions.md`，按需读取 `project-governance-service-api-modeling.md`、`../../software-developer/references/coding-review-deep-dive.md` 或 `../../software-developer/references/testing.md` | 实现与源码CR由软件开发者主责；规则 Skill 不成为第二 owner。只有孤立的 face、impl、ServiceImpl 或普通 MyBatis 用法时，不启用 Wind 专项。 |
| 架构坏味 / 深度代码质量扫描 | `../../software-developer/references/coding-review-deep-dive.md`、`../../software-developer/references/clean-code.md`、`negative-constraints.md` 和项目本地规范 | 先确认最近改动 / diff、指定模块、全仓或仅架构层；默认快速体检只返回 3-5 个最高价值候选，用户明确要求深度扫描才扩展。先按业务语义、边界、契约和失败路径 Review，再追加上帝类、循环依赖、过长方法、Feature Envy、Data Clumps 和复杂度热点等启发式扫描。 |
| Bug 修复 / 调试诊断 / 根因分析 / 测试失败 | `../../software-developer/references/debugging-diagnosis.md`、`../../software-developer/references/testing.md`、`../../software-developer/references/workflow.md` 和项目本地规范 | 先建立可重复反馈环和最小复现，再假设验证、证据采集、最小修复和回归测试；高风险问题补时间线和 5-Why 复盘草稿。 |
| 写测试 / 补测试 / 加测试 / 按 TDD 推进 / 先写失败测试 / 测试选择 / 测试分层 | `../../software-developer/references/testing.md` 和项目本地规范 | 先读 `../../software-developer/references/testing.md` 第 2 节选择测试形态，再定业务事实、保护对象、风险来源、真实链路和替身边界；只有命中 `../../software-developer/references/testing.md` 第 6/12 节专项条件时再读 `../../software-developer/references/testing-practices.md`。 |
| 代码 Review / 源码 CR / PR Review | `project-governance-service-api-modeling.md`、`review-and-output-templates.md`、`../../software-developer/references/coding-review-deep-dive.md`、`../../software-developer/references/clean-code.md`、`negative-constraints.md` | 先裁决能力价值、职责与契约；问题优先，按真实后果定级，给文件行号、风险、证据、建议和验证。 |
| 系统分析设计 / 系分 | `system-analysis-design.md`、`system-analysis-template.md`、`architecture.md`、`production-readiness.md` | 产品语义输入、系统边界、运行时场景、工程规则、模块/契约/数据、规则落地、非功能、验证和 Engineering Handoff；明确要求正式成稿或 PDF 时，工程结论稳定后由当前 Agent 使用可用文档能力整理，`document-authoring` 仅在准入、可用性和调用策略均满足时协同，编辑后回本技能重新校验。 |
| 技术选型 / 架构取舍 | `adr-and-tradeoff.md`、`architecture.md` | 备选方案、决策理由、放弃理由、代价、风险、复审条件；同时说明关键节点/通信边、复杂度从哪里转移到哪里，以及隐藏边是否可观测、可追踪和可回滚。 |
| 追溯历史决策 | `adr-and-tradeoff.md` 的“追溯历史决策” | 有出处的原始动因写明来源，缺少依据时标为待考。需要复审时另列当前测量支持的结论。 |
| 分布式一致性 / MQ / 对账 / 补偿 | `distributed-consistency.md`、`production-readiness.md` | 业务不变量、事务边界、幂等、去重、补偿、对账、告警和一致性窗口。 |
| 遗留系统改造 / 迁移 | `refactoring-design-template.md`、`evolutionary-architecture.md`、`adr-and-tradeoff.md`、`production-readiness.md` | 先判断独立重构设计准入，再固定行为不变量、MIG 切片、契约测试、双写/回填/切流、灰度、回滚和下线标准；局部行为保持重构只用任务卡和测试保护。 |
| 架构腐朽 / 排熵 / 可删除性评审 / 不敢删 / 承重 bug | `evolutionary-architecture.md`、`../../software-developer/references/coding-review-deep-dive.md`、`adr-and-tradeoff.md`、`production-readiness.md` | 可删除性、局部推理边界、承重行为、废弃 API / dead path、概念膨胀、事实源分裂、治理自腐、守卫自检、下线候选和最小排熵计划。 |
| 系统实现范围内的安全架构 / 权限 / 租户 / 敏感数据 / Spring Security | `security-architecture.md`、`negative-constraints.md` | 消费既有安全不变量，落地认证授权、隔离、密钥、审计和安全测试；Spring 项目追加 SecurityFilterChain、方法级授权、CSRF、CORS、代理头、限流和错误响应检查。跨业务、资金、协议、身份、数据与运行层的安全判断和残余风险准出交 `security-engineering-expert`。 |
| 生产变更 / 上线评审 | `production-readiness.md`、`review-and-output-templates.md`、`negative-constraints.md` | 影响范围、灰度、开关、监控、应急、回滚、审计、验收。 |
| 生产现象 / 线上异常 / 故障排查 | `../../software-developer/references/debugging-diagnosis.md`、`production-readiness.md`、`negative-constraints.md` | 先定影响面、时间线、止血和只读证据，再做根因假设、最小修复、回滚和复盘。 |
| 数据库迁移 / 修数 / 回填 | `production-readiness.md`、`review-and-output-templates.md`、`negative-constraints.md` | dry-run、备份、分批、校验、审计、回滚和新旧版本兼容。 |
| 外部 API / SDK / 云产品 / 第三方服务 / 版本升级 | `external-knowledge-verification.md`、`adr-and-tradeoff.md`、`production-readiness.md`、`negative-constraints.md` | 先过外部知识时效性门禁，核验官方文档、release notes、项目 lockfile 或本地依赖树，再说明兼容、安全、许可、成本、回滚和 owner。 |
| 微服务拆分判断 | `evolutionary-architecture.md`、`architecture.md`、`adr-and-tradeoff.md` | 业务边界、数据归属、团队运维能力、故障隔离；边界不清优先模块化单体。 |
| AI 产品效果评审 | `ai-assisted-engineering.md` 的“AI 产品效果评审” | 按用户任务、失败后果和接手结果判断已验证的上线范围。 |
| 性能与容量问题 | `production-readiness.md`、`language-agnostic-architecture.md` | SLO、容量基线、压测、瓶颈、限流降级、观测指标和回滚阈值。 |
| AI 编码协作 / OpenSpec 到代码 / 多 Agent 编排 / 上下文衰减治理 | `ai-assisted-engineering.md`；真实恢复、交接或已获准的多 Agent/Wave 编排才读 `ai-large-project-orchestration.md`，实际采用受控工程执行 Loop 才读 `cad-mode.md`；按 `../SKILL.md` 的决策与证据要求核对任务契约，不因流程跨度自动展开协调流程 | 使用项目已选择的规格、测试和评审方法，不要求补齐 OpenSpec / Superpowers。来自业务 MVP 或 AI Native 产品上下文时消费已确认的 Hardened Candidate、AI Native 交接结论或等价用户与项目事实；受控工程执行 Loop 只消费已满足门禁的单个任务包或阶段切片，并服从授权、Git、用户中断和停止条件。 |
| AI 生成代码审查 | `../../software-developer/references/coding-review-deep-dive.md`，出现依赖或权限风险时补 `negative-constraints.md` | 查幻觉、越界修改、缺失测试、无主依赖、Git 操作和高风险擅自决策；不因代码由 AI 生成加载能力地图或编排。 |
| 技能自检 / 模拟验收 | `acceptance-scenarios.md`、`skill-tree.md` | 一致性、自解释、可执行、克制性和生产意识。 |

## 组合场景处理

- **项目 AGENTS.md 初始化 / 改进**：直接读取 `project-agents-template.md`，从项目事实形成最小规则；Java/Wind 专项按实际信号交规则 Skill 补充，不加载整套长期治理规范或强制指定规划框架。

- **系分 + 生产变更**：先用 `system-analysis-design.md` 固定背景、目标、边界和详细设计，再用 `production-readiness.md` 检查 SLO、容量、灰度、监控、应急和回滚。
- **系分 + 高风险重构 / 迁移**：目标结构以 `system-analysis-template.md` 为准；跨模块、公共契约、数据迁移、核心链路替换、双轨切流或旧能力退役再读 `refactoring-design-template.md` 设计迁移路径。局部、行为保持且可测试的重构不创建独立重构设计文档。
- **PRD/产品方案 + 系统设计**：先用 `product-design.md` 检查目标、核心业务用例、对象状态、规则、数据和验收是否足以支撑工程落地；缺口回到产品专家补齐，已确认内容再进入 `architecture.md` 和 `system-analysis-design.md`。
- **非标工程问题 + 编码任务**：先用 `architecture.md` 的“1.3 非标工程问题”固定问题机制、影响面、候选方案、最小可逆实验和验证命令；需要代码时再进入 `../../software-developer/references/workflow.md`、`../../software-developer/references/testing.md` 和项目本地规范，优先构造失败测试或可复现反馈环。
- **技术选型 + 新依赖**：先用 `adr-and-tradeoff.md` 比较备选方案，说明新增节点、通信边、隐藏状态、观测入口和退出策略，再用 `negative-constraints.md` 检查依赖必要性、许可证、安全风险和维护责任。
- **外部 API / SDK / 云产品版本变化**：先用 `external-knowledge-verification.md` 的外部知识时效性门禁核验权威来源、版本、生效/发布日期和本地实际依赖，再用 `adr-and-tradeoff.md`、`production-readiness.md` 和 `negative-constraints.md` 检查兼容、安全、成本、上线和回滚。
- **Java Review + 公共契约变更**：先用项目本地规范和 `../../software-developer/references/coding-review-deep-dive.md` 查代码、边界与契约语义，再用 `review-and-output-templates.md` 检查兼容性治理；涉及项目级模块/API/DB 约规时再读 `project-governance-standards.md`。
- **Java 通用约规 + Wind 条件专项 + 代码实现 / CR / TDD**：源码实现、CR与测试由软件开发者主责，所有 Java 项目先消费 `wind-coding-conventions` 的通用 Java 细则；只有项目本地声明、依赖坐标、包名/import、Wind 类型、模块结构或任务上下文构成 Wind 高置信度信号时才读取 Wind 专项。纯规则任务交给规则 Skill，源码级任务继续读取 `project-governance-service-api-modeling.md`、`../../software-developer/references/coding-review-deep-dive.md` 或 `../../software-developer/references/testing.md`。
- **Java Review + 代码质量深化**：先用 `../../software-developer/references/coding-review-deep-dive.md` 按业务语义、边界方向、契约完整性、失败路径和工程一致性检查，再追加架构坏味启发式扫描，最后回到具体强规约。
- **Bug 修复 + TDD**：先用 `../../software-developer/references/debugging-diagnosis.md` 建立稳定失败反馈环，再用 `../../software-developer/references/testing.md` 选择回归测试形态；修复后必须证明原失败路径通过且旧行为未回退。
- **快速编码 + 测试后置**：先按 `../../software-developer/references/workflow.md` 判断是否满足快速编码准入；满足时合并轻量 Clarify / Design / Plan，连续完成最小实现，再集中补测试、验证和 CR。发现语义未决、范围扩大、公共契约或高风险边界时立即退出快速路径，不得借“仅编码”继续推进。
- **业务驱动验证 + TDD**：先用 `product-design.md` 第 3.3 节把业务目标、参与方、行为、对象规则、质量属性、验收样例、节点/通信边和状态传播分为可代码化、可观测化和可评审化，再用 `../../software-developer/references/testing.md` 选择第一批失败测试候选；不要把业务确认、合规确认、运营验收或隐藏边排障强行写成单元测试。
- **生产现象 + 代码修复**：先只读采集影响面、故障时间线、日志、指标和数据事实，再按 `../../software-developer/references/debugging-diagnosis.md` 收敛根因；高风险问题修复后补 5-Why 复盘草稿，需要上线或数据处理时补充 `production-readiness.md` 和 `negative-constraints.md`。
- **DDD/分层架构 + 写测试/TDD**：先用 `../../software-developer/references/testing.md` 第 2 节选择测试形态，再用第 6 节定位保护事实和测试层级；只有命中 Domain Service / Policy / Specification、Application Service / Use Case、Repository / DAO / Mapper 或第 12 节专项条件时，再读 `../../software-developer/references/testing-practices.md`。
- **微服务拆分 + 数据一致性**：先确认业务边界、数据归属和团队能力，再设计事务边界、幂等、补偿、对账、告警和人工兜底。
- **遗留系统迁移 + 生产发布**：优先小步迁移，使用防腐层、双写/回填/切流、契约测试和灰度观测，避免一次性替换核心链路。
- **安全改造 + 遗留系统**：先识别现有权限和数据隔离缺口，再用防腐层、灰度开关和回归测试逐步收敛，不一次性重写认证授权体系。
- **AI 编码协作 + Java/Spring 修改**：加载项目本地规范、`wind-coding-conventions` 的通用 Java 层与 `../../software-developer/references/coding-review-deep-dive.md`；Wind 专项按依赖或上下文启用。已有 AI 协作机制时按 `ai-assisted-engineering.md` 消费其分工与证据，不要求补建 OpenSpec、Superpowers 或 Harness。若进入受控工程执行 Loop，再读 `cad-mode.md` 确认工程准入与逐轮推进边界。
- **AI 编码协作 + 高风险生产行为**：从项目已确认的需求、设计、源码和验证中核对业务不变量、验收场景与回滚边界，再补充 `production-readiness.md`、`negative-constraints.md` 和专项安全/一致性规范；已有 OpenSpec 时消费它，不把指定文档作为风险控制的替代。
- **AI 编码协作 + 中大型长任务**：需求不清时只暂停依赖该缺口的动作，由现有产品/系分事实或对应 Owner 补齐；真实恢复、交接或已获准的编排才读 `ai-large-project-orchestration.md` 对应章节。上下文账本、阶段状态、原子任务包、Wave 依赖、验证矩阵、暂停恢复和收口流程按实际需要取用；目标与授权已清楚的多文件任务直接执行。
- **GSD-like 编排 + 受控工程执行 Loop**：先用 `ai-large-project-orchestration.md` 拆出 Stage、Wave 和原子任务包，再只对已选定且门禁完整的单个 Task ID 或阶段切片读取 `cad-mode.md`。不得把整个大项目直接交给工程执行 Loop，不得把 Roadmap、Wave 或任务清单当作 Plan Grant / Execution Grant。

## 输出路由

- 用户要“审查”：输出问题优先的 Review，给严重级别、证据、建议和验证。
- 用户要“接手/分析陌生代码库”：输出代码库定位、入口、核心模块、关键链路、本地验证、主要风险和下一步，不自动创建新文档。
- 用户要“架构坏味/深度质量扫描”：在普通 Review 后输出坏味、证据、风险和最小整改步骤，避免无边界重构。
- 用户要“设计”：输出架构方案或系分结构，必须包含目标、非目标、边界、数据、可靠性、安全、验证和发布。
- 用户要“处理非标工程问题 / 无标准答案问题”：读取 `architecture.md`，先输出非标工程问题卡和最小可逆实验；只有验证路径、写入边界和风险 owner 清楚后，才进入实现、重构、TDD 或 GSD / 工程执行。
- 用户要“画图 / 图形化产物”：读取 `diagram-output.md`，先说明图形目标、图形类型和工程落点；正式图形化交付默认只生成 SVG 并报告验证结论；Mermaid/Markdown 草图、PNG/PDF/截图等其他格式只在用户明确提出时生成。
- 用户要“写测试 / 补测试 / 加测试 / 按 TDD 推进”：先输出或执行测试选择，说明测试层级、真实链路、替身边界、断言事实和验证命令；TDD 场景先构造失败测试，再推进实现。
- 用户要“修 Bug / 查异常 / 诊断失败”：先输出或执行复现与证据计划，说明反馈环、假设、插桩边界、最小修复和回归验证；生产故障补事实时间线和 5-Why 复盘草稿。
- 用户要“选型”：输出 ADR 风格的取舍，不只给结论。
- 用户要“上线”：输出生产就绪检查、风险清单、回滚和监控。
- 用户要“改代码 / 用 AI 写代码”：按 `../../software-developer/references/workflow.md` 从源码、调用方、测试和项目约规取得依据，在授权内完成实现、验证及必要评审。局部技术选择自行处理；只有未决业务、公共契约或风险取舍才澄清依赖项。任务规模不自动要求设计文档、OpenSpec、Harness Plan 或用户审批；项目已有明确要求时遵循。
- 用户要“多 Agent 协作”：按实际可分任务及现有授权选择协作，工作依据与验收沿用原任务。只有真实恢复、跨责任人交接或已获准的编排才读取 `ai-large-project-orchestration.md` 对应章节；项目已采用的方法按需消费，不补建流程全套。IDE 工具选择读 `../../software-developer/references/ide-assisted-coding.md`，不因使用工具新增协调角色。
- 用户只要“建议”：克制输出不超过 3 个高价值方向，必要时说明假设。

## 路由红线

1. 不得只按关键词路由；必须结合业务风险、技术栈、目标产物和生产影响。
2. 不得把 Java/Spring 规则强套到非 Java 项目。
3. 不得把 Review 输出成泛泛总结；发现问题时必须问题优先。
4. 不得在边界、数据归属、运维能力不清时建议微服务拆分。
5. 不得对生产变更给“可直接上线”结论，除非已覆盖验证、灰度、监控、回滚和残余风险。
6. 不得把安全、数据一致性和遗留系统迁移当作普通 CRUD 或简单重构处理。
7. 不得为了完整性加载所有 reference；只加载对当前判断有用的最小集合。
8. 不得在没有复现、证据或可验证假设时直接大范围改代码。
