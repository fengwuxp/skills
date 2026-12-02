---
name: software-developer
description: |
  用户要求理解现有代码以完成工程任务、功能实现、代码修改、Bug诊断与修复、测试/TDD、源码CR、行为保持的局部重构、构建验证或使用IDE/MCP编码时触发。系统架构、公共能力定位、跨模块责任与质量属性取舍由senior-software-architect提供；本Skill负责局部设计、实际代码变更和验证交付。纯产品语义、纯架构方案、独立约规检查与只按结构输入生成脚手架不触发。
---

# 软件开发者

## 定位与契约

为当前Agent提供可独立调用的软件开发能力：从用户目标与现有工程出发，完成有依据的局部设计、最小必要修改和真实验证。输入可以是直接任务、源码、调用方、已有测试及项目规则，不要求先有架构文档或交接卡。输出是授权范围内的真实diff、验证结果和未覆盖边界；只读诊断或CR输出有依据的结论，不擅自修复。

知止者持有统一目标、授权与最终交付；本Skill承担工程实现，架构师提供系统责任、公共契约及架构取舍。两个能力可由同一Agent按需装载，不创建第二Owner、必经会商或新的审批。开发者保有局部设计判断，不能退化成等待完整方案才改文件的执行器。

## 直接执行

1. **理解现状**：读当前任务需要的项目规则、入口、实现、调用方、配置和测试，确认实际行为及已有能力。经验用于选择观察方向，不能先套熟悉结构再寻找支持材料；不以读完全仓为开工条件。
2. **定位差量**：以当前目标、契约及失败证据确定修改位置。已有能力适用时直接使用或组合，具体缺口才支持增强或新建；实现、测试与公共承诺不能混同。
3. **实现与反馈**：在明确授权内完成最小正确修改，选择与风险相称的测试、诊断和构建。真实反馈可修正局部解法；不能为测试绿而改验收、吞错或绕过必要边界。
4. **验收与收口**：回读diff和受影响调用方，验证用户入口与必要失败边界，保留未确认结果。验证充分就交付，不顺手扩需求、重构或增加治理文档。

详细执行规则归 `references/workflow.md`。简单可逆任务直接推进；多文件、AI参与或跨轮执行不自动要求OpenSpec、Harness Plan、阶段卡或重新授权。Git、安装、外发、部署、删除与生产按当前任务及项目授权处理，Skill不授予这些权限。

## 何时需要架构判断

局部算法、既定契约内的空值处理、复用现有能力、测试完善和安全重命名由本能力直接判断。需要新增或改变模块责任、数据归属、公共语义与兼容、事务及恢复责任、基础依赖或质量属性取舍时，读取架构师对应专题，再依据当前授权推进；只有真实业务或风险决策缺口才暂停相关动作并交有权者，不停止独立工作。

能力价值、职责封装与可依赖契约的共用权威为 `../senior-software-architect/references/project-governance-service-api-modeling.md`。涉及接口/方法设计、写回或源码CR时按需读取其“能力价值与架构裁决”及相关契约章节，不先加载整套架构入口。共享规则不复制到本包；架构方案、ADR与系分由 `senior-software-architect` 承接。

## 必需依据与工具

- 实际代码或测试写入时读取 `../llm-coding-hygiene/SKILL.md`，其规则只提供编码卫生，不接管执行；只读CR不因本条默认展开它。
- 所有源码修改与源码CR读取 `../wind-coding-conventions/references/code-style.md`，按当前项目的样式与工具链执行。Java再加载该Skill的通用Java约规，存在Wind依赖等明确证据才读取Wind专项；测试写入读取适用测试约规。缺少必需能力只暂停依赖它的写入，不自动安装或用摘要替代正文。
- IDEA已连接且项目匹配时，按 `references/ide-assisted-coding.md` 选择语义阅读、重构、检查或运行反馈。实际schema与返回状态优先；IDE不可用不阻止已有工具足以完成的工作。工具回退不等于省略必需规则。
- 支付、安全、产品或界面语义存在专项缺口时，装载相应专业能力，不能用工程默认值补业务决定。专业判断和工具结果都不替代真实执行证据。

## 按任务读取

| 当前任务 | 最小读取路径 |
| --- | --- |
| 实现、代码修改、局部重构 | `references/workflow.md` 的“代码修改前”“代码修改后（必须验证）”及命令选择；契约已有依据时直接落实 |
| Bug、异常、测试失败 | `references/debugging-diagnosis.md`；按风险复现并定位根因，回归形态读 `references/testing.md` |
| 测试或TDD | `references/testing.md`；按测试对象路由到包内 `references/testing-practices.md` 或具体实践，不一次读全部 |
| Java Service真实流程测试 | `references/testing-practices-java-service-flow.md` 及项目测试底座 |
| 源码CR、diff或代码质量 | `references/coding-review-deep-dive.md`；普通CR直接报告证据与后果，不为低影响变更新建正式报告 |
| 可读性与代码整理 | `references/clean-code.md`；保持当前行为，不用长度或类数量代替职责判断 |
| IDE、MCP语义操作、运行或调试 | `references/ide-assisted-coding.md` 当前需要的章节 |
| 生成文件或脚手架的后续修改 | `references/workflow.md` 的“生成产物与脚手架”；按实际维护权威修改，不凭文件头判断 |
| 系统边界、迁移、生产风险 | 架构师的 `../senior-software-architect/references/architecture.md`、`../senior-software-architect/references/refactoring-design-template.md` 或 `../senior-software-architect/references/production-readiness.md` 对应章节；不复制其判断规则 |

## 交付与停止

实现交付说明改了什么、为何必要、实际测试了什么及哪些仍未知；不用生成文件、工具启动、预览、编译或覆盖率替代业务完成。运行结果未知时先查原执行，不能盲目重试副作用。

源码CR需回到源码、调用路径和契约；每项发现给出具体触发、后果及最小建议。独立Checker按任务风险安排，同一Agent加载两个Skill不构成独立审查。正式结构化CR沿用架构师的 `../senior-software-architect/references/review-and-output-templates.md` 与显式交付检查器；普通CR不强制成文。

不得削弱权限、必要校验、持久化、幂等、错误传播、安全或兼容来换取更短代码；不得把无当前调用等同无价值，不为想象中的复用新增平台、接口或配置。已达成目标且无新的范围内缺陷时收口。
