# 软件开发者来源与迁移边界

## 使用时机

维护本包或追溯来源时读取；普通实现不因此加载来源全集。

## 按任务读取索引

| 任务 | 优先读取 | 跳过 |
| --- | --- | --- |
| 核对IDE工具来源与版本 | `IDE 辅助编码与运行证据` | 不以官方文档证明本机已执行 |
| 核对编码规则归属 | `执行专题迁移` | 不复制旧正文或历史评分 |

## IDE 辅助编码与运行证据

- 2026-12-01 实读 JetBrains [MCP Server 官方说明](https://www.jetbrains.com/help/idea/mcp-server.html)（页面标记2026.3 Help）及 [Agent Skills in IntelliJ IDEA](https://blog.jetbrains.com/idea/2026/08/agent-skills-in-intellij-idea/)。前者核对项目选择、语义阅读、重构、检查、执行及按需工具暴露，后者核对 `ij-debugger` 的用途。Context7本次查询失败，改用官方正文；官方文档版本不证明本机IDE版本。
- 同轮读取当前会话工具schema，并在已打开项目实际验证仓库识别、文件读取、调用层次及测试入口发现。发现文档与运行时部分参数不同，因此 `../../software-developer/references/ide-assisted-coding.md` 只保存选择、返回语义和安全续接方法，具体参数按实际schema核对。工具目录出现不等于该项目可用，源码/调用图不等于运行证据；未把只读探针扩写为已验证重构、构建或调试。
- 方法归位于 `../../software-developer/references/ide-assisted-coding.md`，由入口与 `../../software-developer/references/workflow.md` 按需引用；现有编码、测试和样式规则保留原权威。未复制官方正文、脚本或第三方Skill，未安装 `ij-debugger`，未改变IDE连接或免确认设置。IDE/插件/schema、项目或工作树变化时复核，不固化本机路径、端口、认证或运行状态。

## 执行专题迁移

2026-12-01 从 senior-software-architect 迁移工作流、调试、测试及其分支实践、源码CR、代码整洁与IDE专题，保持原规则语义并修正跨包引用。历史公开材料与有限采用范围仍回指 `../../senior-software-architect/references/source-map.md` 对应条目；共享架构契约保留原权威。本次结构迁移不证明代码质量、性能或模型收益提升。

新包不复制官方脚本或外部Skill，不自动安装工具、改IDE权限或操作Git；工具与项目实际版本变化时按当前schema复核。
