# 架构师公开来源与应用记录
本文记录 `资深架构师` Skill 已参考的公开工程资料、读取状态、应用位置和不吸收边界。它不是架构方法论正文；处理具体架构、Review、测试、生产变更或 AI 协作时，仍应读取对应专项 reference。
## 使用时机
- 需要核对架构师 Skill 吸收过哪些公开来源、来源许可证、读取日期和应用位置。
- 用户要求继续从外部工程实践仓库、文章或指南中提炼可迁移规则。
- 修改 `README.md` 外部参考来源、`../../software-developer/references/coding-review-deep-dive.md`、`../../software-developer/references/workflow.md`、`production-readiness.md` 或相关验证脚本前，需要确认既有归因边界。
## 不适用场景
- 不用于直接回答代码 Review、架构方案、生产变更或测试设计；这些任务应回到对应 reference。
- 不把外部资料当作当前项目事实、组织制度或生产审批结论。
- 不复制外部仓库的脚本、模板、品牌表达、大段原文或未审查资产。
## 读取后必须产出
- 来源状态：URL、读取日期、许可证或归因要求、读取到的公开内容范围。
- 应用记录：迁移成了哪些规则，落到哪些仓库文件。
- 不吸收边界：哪些内容不适合进入本 Skill，原因是什么。
## 需要继续读取的 reference
- 代码 Review 方法读 `../../software-developer/references/coding-review-deep-dive.md`。
- PR、提交、验证和 Git 边界读 `../../software-developer/references/workflow.md`。
- 生产、紧急变更和上线边界读 `production-readiness.md`。
- 运行时外部来源读取与核验读 `external-knowledge-verification.md` 的“外部知识时效性门禁”；只有维护 Skills 源仓库时才额外遵守该源仓库根目录 `AGENTS.md`。
## 按任务读取索引
| 任务 | 优先读取 | 跳过 |
| --- | --- | --- |
| 核对 Google 工程实践应用记录 | `已参考的公开来源`、`应用记录` | 不重新读取所有 Review 正文 |
| 核对命名与抽象屏障 | `命名与抽象：SICP 对照核验` | 不把命名或分层数量当作设计质量 |
| 核对业务用例驱动架构文章应用记录 | `微信公众号文章：软件架构别再瞎设计了`、`应用记录` | 不把宣导性原文当作完整架构方法论 |
| 核对 Clean Architecture 整洁架构文章应用记录 | `微信公众号文章：Clean Architecture 整洁架构`、`应用记录` | 不把四层图、比喻或原文表格复制为固定模板 |
| 核对架构设计三原则文章应用记录 | `微信公众号文章：架构设计三原则`、`应用记录` | 不复制文章案例、代码示例或宣导表达 |
| 核对类似系统调研与适配依据 | `微信公众号文章：AI时代，究竟怎么做架构设计？` | 不把历史案例、技术栈或作者性能数字当成本项目事实 |
| 核对架构设计真功夫文章应用记录 | `微信公众号文章：认知跃迁16-如何练成架构设计真功夫`、`https://mp.weixin.qq.com/s/6EFJZpH39ryWA3u_Wlxuzw`、作者：`李文强`、2026-06-03 15:54:27、`拆分与合并的 V 字判断`、长期交付成本、小闭环决策澄清门禁 | 不能替代功能归类、边界划分、颗粒度和长期交付成本判断 |
| 核对架构师底层思维文章应用记录 | `微信公众号文章：架构师底层思维能力要求`、`应用记录` | 不复制原文图片、书籍推荐或鸡汤式表达 |
| 核对通信复杂度文章应用记录 | `微信公众号文章：软件复杂性的本质是通信复杂性`、`应用记录` | 不把通信复杂度绝对化为唯一复杂度来源 |
| 核对软件设计哲学读书笔记应用记录 | `微信公众号文章：《软件设计的哲学》读书笔记组`、`应用记录` | 不把读书笔记写成官方标准或吞异常依据 |
| 核对问题核心诊断与变化治理来源 | `微信公众号文章：问题核心诊断与变化治理组`、`应用记录` | 不把传统文化或医学类比写成架构结论 |
| 核对 DDD、开发原则和架构取舍文章应用记录 | `微信公众号文章：DDD、开发原则与架构取舍组`、`应用记录` | 不复制表格、代码示例、参考资料列表或作者表达 |
| 核对 AI 辅助画图和架构图来源 | `AI 辅助画图与架构图公开来源组`、`应用记录` | 不把工具输出当作架构质量结论 |
| 核对 AI 编码 GSD 工作流文章应用记录 | `微信公众号文章：GSD 工作流`、`应用记录` | 不照搬外部命令、文件体系或自动提交习惯 |
| 核对 Codex 官方团队运行时协作文章应用记录 | `微信公众号文章：Codex 官方团队：如何把 Codex 用到极致`、`应用记录` | 不把平台功能当成当前工具可用性或执行授权 |
| 核对 Ponytail 最小正确实现来源 | `Ponytail Codex 插件`、`应用记录` | 不把插件 hook 或“少写代码”当作默认工程授权 |
| 核对 AI Native 架构师文章应用记录 | `微信公众号文章：放下代码：AI Native是通往架构师的快车道`、`应用记录` | 不把“少写代码”当成放弃编码能力、验证或生产责任 |
| 核对 AI 产品进入旧系统复盘来源 | `微信公众号文章：置身钉内`、`应用记录` | 不把公开转述/OCR 材料当官方事实或架构结论 |
| 核对 AI 全栈工作流文章应用记录 | `微信公众号文章：从一份模糊需求，到一套可开发系统`、`应用记录` | 不把原型或页面愿望当工程边界 |
| 核对需求分析与设计基础文章应用记录 | `微信公众号文章：需求分析和设计活动关键要点总结`、`应用记录` | 不复制 GJB 章节表述、推荐书目或作者表达 |
| 核对业务驱动架构与验证来源 | `业务驱动架构与验证公开来源组`、`应用记录` | 不把通用方法论当作项目事实 |
| 核对业务架构 / 技术架构同质性来源 | `业务驱动架构与验证公开来源组`、`应用记录` | 不把技术平台当产品本身 |
| 核对代码坏味与架构体检来源 | `已参考的公开来源：架构健康扫描与复杂度热点`、`应用记录` | 不把启发式阈值和工具输出写成 CR 结论 |
| 核对架构能力分工、抽象与运行验证 | `已参考的公开来源：架构设计 TOP 10 Skill` | 不把仓库星数、文档能力或脚本输出当作效果证据 |
| 核对能力提供者、行为替代与资源生命周期 | `能力提供者：Linux 与面向对象对照` | 不将系统调用、内核对象或特权机制直接搬入业务模型 |
| 新增外部来源 | `读取与归因规则`、`提炼边界` | 不把未读正文的来源标为已吸收 |
| 审查来源是否可继续使用 | `读取与归因规则`、`已参考的公开来源` | 不用历史记录替代最新核验 |
| 需要最新外部 API、SDK、云产品、法规或安全基线结论 | 本文确认来源历史，再回 `external-knowledge-verification.md` 的外部知识时效性门禁 | 不把读取日期当成当前核验日期 |
## 命名与抽象：SICP 对照核验

- 发现来源：[《架构：命名》](https://mp.weixin.qq.com/s/4L6SGQtotRvOHPb6x13trg)、[《架构：抽象》](https://mp.weixin.qq.com/s/95SCMTWziSUIThPiUQeEtg)，账号“思想工匠”，页面分别显示 2026-09-05 11:48、2026-09-06 09:37，北京；页面未显示独立作者字段。2026-10-10 常规网页读取失败后，通过 Codex in-app Browser 实际读取标题、账号、时间和正文文字；未以图片单独支持结论。
- 一手核验：SICP Comparison Edition 的 [Guy L. Steele Jr. 2021 年序言](https://sicp.sourceacademy.org/chapters/foreword02.html)、[1.1.8 黑箱抽象](https://sicp.sourceacademy.org/chapters/1.1.8.html)和[2.1.2 抽象屏障](https://sicp.sourceacademy.org/chapters/2.1.2.html)相关正文已读。区分 JavaScript 版序言与原版正文，不把序言中的工作词汇论述归给原版作者；网页为本轮所读版本，未作整书核验。
- 应用：在 `project-governance-service-api-modeling.md` 的“契约与实现对齐”核对名称承诺、调用者免于理解的内部细节与实际变化范围，复用已有设计/CR 路由；案例验证完成状态误称、机制泄露及表示替换的行为边界。
- 不吸收：不复制文章、书中原文/代码/图像，不把常见模式自动提升为通用平台、DSL、接口类型或固定分层。文章观点只作方法线索；项目规则及可观察契约决定取舍，来源核验不等于模型行为提升。

## 能力提供者：Linux 与面向对象对照

2026-11-09 读取以下一手资料的指定章节，分别记录系统事实与本项目转译；华夏智慧沿用本项目已有“正名责实、察同辨异、知止有度”工程镜片，不把经典解释当作 Linux 设计来源。

| 来源及实际读取范围 | 可迁移启发与边界 |
| --- | --- |
| [Linux VFS](https://docs.kernel.org/filesystems/vfs.html)：Introduction、Inode/File Object 与 file_operations。 | 共同访问协议与具体实现分离，资源对象和打开后的使用状态分开。只借鉴职责与分派关系；未锁定内核 tag，不复制操作表布局、目录结构或假定所有资源支持全部操作。 |
| Linux man-pages [open(2)](https://man7.org/linux/man-pages/man2/open.2.html)、[dup(2)](https://man7.org/linux/man-pages/man2/dup.2.html)、[close(2)](https://man7.org/linux/man-pages/man2/close.2.html)：描述符、open file description、共享偏移与关闭章节。 | 路径、资源、打开状态和引用不是同一对象；重复描述符可共享使用状态，关闭一个引用不自动销毁资源或终止在途调用。业务会话和借用规则须按自身契约确定，不照搬 POSIX/Linux 细节。 |
| [read(2)](https://man7.org/linux/man-pages/man2/read.2.html)、[write(2)](https://man7.org/linux/man-pages/man2/write.2.html)：返回值与 NOTES；[lseek(2)](https://man7.org/linux/man-pages/man2/lseek.2.html)：ERRORS。 | 短读/短写可以成功；写入返回不保证持久化；管道、socket/FIFO 的 seek 可报 ESPIPE。统一调用形式必须保留进度、适用范围和保证层级，不能推导成全部可 seek、自动事务或每个业务操作都要 fsync。 |
| [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html)：DESCRIPTION。 | Linux capabilities 将传统超级用户特权拆分，是权限机制；本项目“能力”表示操作及保证，二者不能混同，工具存在也不产生执行授权。 |
| Liskov / Wing，[A Behavioral Notion of Subtyping](https://www.cs.cmu.edu/~wing/publications/LiskovWing94.pdf)，1994，摘要与引言。 | 按规格与可观察行为判断替代，类型或继承关系不足以证明可替代；不声称通读全部证明，也不推导为所有实现输出逐字相同或必须使用继承。 |

应用：`project-governance-service-api-modeling.md` 从模块定性与问题类别定义提供者，再区分接口、资源与授权，细化保证层级、行为替代和资源使用范围；入口提示读取该权威。具体需求作为能力组合与覆盖验证的实例，不按当前调用清单裁剪职责内必要操作；这是本项目的架构转译，不冒充 Linux 文档原句。`senior-provider-definition` 行为题集覆盖有状态/无状态、必需/可选操作、部分进展/完整结果、借用/释放、能力/授权及基础职责与需求实例的区别。类型形式、类数量或 Linux 类比不成为新的准入门槛；结构检查和隔离样例均不证明内核行为、生产效果或稳定提升。

只保存方法转述和来源索引，不复制原文、论文、示例代码或图片；系统实现细节、权限行为和 ABI 用于真实项目时须按实际平台与版本重新核验。

## 读取与归因规则
- 分析、提炼或吸收外部资料时，必须以实际读取到的正文、仓库文件或官方页面为依据。
- 微信文章等动态页面必须先通过 Playwright 或等价浏览器自动化读取标题、作者、发布时间和正文；如果 Playwright 当前通道失败，但公开 HTML 中可读取到标题、作者、发布时间和正文，也可以写成“公开内容用于参考”，但条目必须同时记录 Playwright 尝试状态、公开 HTML 读取状态和读取日期。
- 未读取到正文、页面删除、只剩验证页或正文为空的条目，只能标为“当前不可复核”或“历史索引线索”，不得作为已吸收来源。
- 对无法读取正文、只剩验证页、动态页面失败、仓库不可访问或许可证不明的来源，只能标为待核验，不得作为已吸收来源。
- 条目中的英文术语、分层名称和能力边界可能是 Skill 为统一输出做的标准化表达，不代表原文逐字表述；需要引用作者原话时必须重新读取正文并核对。
- 进入 Skill 的内容只保留可迁移的方法、检查项、路由和边界；不复制原文、示例、图像、品牌表达或组织内部流程。
- 从文章吸收的内容只作为工程判断问题、检查项、路由和边界，不作为生产、资金、安全、合规、外部 API、SDK、云产品、法规规则或上线结论。
- 涉及许可证、归因或派生要求时，README 或本文必须记录来源和边界；需要复用具体文本、脚本或资产时必须另做许可证确认和供应链安全审查。
- 本文只记录历史读取状态和应用位置，不代表来源仍然最新可用；具体任务涉及外部 API、SDK、云产品、法规、安全基线或支付清算网络时，必须回到 `external-knowledge-verification.md` 的外部知识时效性门禁，重新记录来源、版本或发布日期、适用范围、核验日期和确认方。
## 外部请求幂等与结果未知

- 来源：[Stripe Idempotent requests](https://docs.stripe.com/api/idempotent_requests)、[Adyen API idempotency](https://docs.adyen.com/development-resources/api-idempotency)；2026-10-06 实际读取官方正文，页面未声明固定文档版本，具体集成须重新核验账户、端点与契约。
- 应用：`distributed-consistency.md` 区分业务唯一身份与请求重放键，允许首次生成并保存 UUID 等不透明键；同一请求重试复用，限定作用域、参数、期限和结果未知时的恢复边界。
- 限制：只吸收抽象方法并另写合成用例，不复制原文或示例，不移植厂商键长、有效期、HTTP 头或默认重试次数；不能由同一键推出跨区域、工具或服务商全局去重，也不将关闭幂等保护作为默认降级方式。来源读取与静态案例均不证明消费系统已经正确实现。

## 微信公众号文章：AI时代，究竟怎么做架构设计？

- 来源：`https://mp.weixin.qq.com/s/pHZCyEVIQeNnBeNnr_QPdg`；标题：`AI时代，究竟怎么做架构设计？（2/100）`；作者：`58沈剑`；公众号：`架构师之路`；发布时间：2026-09-15 08:16 Asia/Shanghai；读取日期：2026-09-15。
- 读取状态：常规网页抓取失败后，通过浏览器读取完整正文和补充阅读链接。文章是架构实践观点，正文未引用研究论文；不归因于 Google 或 WikiSkill。
- 作者补充案例：`https://mp.weixin.qq.com/s?__biz=MjM5ODYxMDA5OQ==&mid=2651971182&idx=1&sn=d09db09078469cfebcb0cff4ee55e73a&scene=21#wechat_redirect`；标题：`1万属性，100亿数据，每秒10万吞吐，架构如何设计？`；作者：`KG沈剑`；发表于 2022-09-01 22:46 Asia/Shanghai；2026-09-15 通过浏览器读完正文。只参考存储、属性和检索职责的演进依据；性能数字未独立复现。
- 独立核验：SEI ADD 3.0 官方介绍 `https://www.sei.cmu.edu/library/add-30-rethinking-drivers-and-decisions-in-the-design-process/`，页面日期 2015-04-28；2026-09-15 已读介绍正文，支持参考架构、框架与迭代设计的既有方法依据。演示 PDF 两次获取超时，不声明已读全文。
- 独立核验：SEI ATAM 沿用本文“已参考的公开来源：架构验证方法组”的既有链接；2026-09-15 已读方法概要，支持按业务目标与质量场景分析取舍；未逐篇读取集合内报告，不引入完整 ATAM 组织流程。
- 适配反例：MongoDB 官方案例 `https://www.mongodb.com/resources/solutions/use-cases/mongodb-case-study-craigslist`；2026-09-15 已读正文，叙述 2011 年历史归档迁移，不能证明 Craigslist 当前在线主链路选型；厂商自述不等于独立性能审计。
- 许可证与时效：微信文章未见明确复用许可；上述来源均只保留链接、日期、方法转述和适用边界，不复制正文、图片、代码或宣传表达。涉及当前产品能力或工程选型时重新核验版本与本地条件。

应用记录：`architecture.md` 第 2.1 节维护类似系统调研与适配；`../../software-developer/references/coding-review-deep-dive.md` 按条件路由到该节。新增架构调研行为题集覆盖场景错配、未知来源、重复抽象、简单任务、CR 与验证停止边界；题集结构通过不代表行为收益。

不吸收边界：不把 AI 回答当作来源事实，不照搬案例技术栈、规模或服务数量，不把“每步 Spec 化”变成多套文档；不认为 AI 不能辅助分析瓶颈，也不允许它在没有数据时编造测量结论。既有证据足够时直接决定，不强制行业调研、额外审批或新增 Skill。

## 已参考的公开来源：架构设计 TOP 10 Skill

- 文章：`https://mp.weixin.qq.com/s/X16JwK7STpfnWOfgHt7HTw`，老付 / 乐说有理，2026-11-05 20:00 发布；2026-11-06 使用浏览器读取正文并完整识读两张图片。文章按概念、整体、详细及专项设计整理十个 Skill；所列星数为 2026-10-21 仓库总数，作者注明未逐项实测，不能解释为能力质量排名。
- 一手核验：2026-11-06 读取下表固定修订的十份 `SKILL.md` 及四仓库 MIT 许可证；进一步读取 gstack 评审章节与清单、Senior Architect 的依赖分析脚本关键路径。未执行上游脚本，未审完所有 references，也未验证上游运行效果。

| 仓库与固定修订 | 实读入口 / 范围 |
| --- | --- |
| [garrytan/gstack](https://github.com/garrytan/gstack/tree/12d18a2e1075bfe472c62f55b32f7ea10ed47275/plan-eng-review) | `plan-eng-review/SKILL.md`；`sections/review-sections.md` 中架构、共享代码、测试与性能评审段；`sections/checklist.md`。 |
| [wshobson/agents](https://github.com/wshobson/agents/tree/4bde3168b43c0655c4d00ea2726e631719908a6d/plugins) | `backend-development/skills/` 下 `architecture-patterns`、`api-design-principles`、`saga-orchestration`，以及 `developer-essentials/skills/auth-implementation-patterns` 的入口。 |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/8f082544116fc0d014188e521ca40304cdfc86b0) | `engineering-team/skills/senior-architect`；`engineering/skills/database-schema-designer`、`observability-designer` 的入口；`senior-architect/scripts/dependency_analyzer.py` 的解析、扫描与评分路径。 |
| [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills/tree/078a25cc5bfd8011459be7b91d004e900c1d02d3/skills) | `architecture-designer/SKILL.md`、`cloud-architect/SKILL.md`。 |

应用：复用现有概要/详细设计、REST、权限、深模块与数据库设计规则，不新增平级 Skill。`architecture.md` 明确重要边界的备选须比较责任结构；`project-governance-service-api-modeling.md` 加强共享语义与结果承责判断；`distributed-consistency.md` 补失败时点验证；`production-readiness.md` 补告警实际效果和恢复目标核验。`senior-boundary-outcome` 行为题集承载合成正反例，复用既有评测与准入入口；结构校验与一次模拟均不证明稳定收益。

边界：只转述方法及适用条件，不复制文章图片、正文、上游代码或安装命令。拒绝固定人数/数据量选型、每层必设接口、默认多地域/全组件冗余、补偿必成功或一律逆序等无条件要求；不以强制文档、逐项审批或固定评审产物替代当前任务。上游依赖分析脚本未覆盖 Java/Maven，不作为 Wind 依赖验证工具；监控生成器和静态分析输出未实测，不宣称可直接生产采用。

同日专题补读（沿用上表固定修订）：`api-design-principles/references/rest-best-practices.md` 的分页、批量、版本、错误与幂等；`architecture-patterns/references/advanced-patterns.md` 的跨域转换与上下文映射；`auth-implementation-patterns/references/details.md` 的刷新、撤销与资源归属；`observability-designer/references/dashboard_best_practices.md` 的受众与视图；`cloud-architect/references/cost.md` 的业务单位成本、归属与测量；`architecture-designer/references/nfr-checklist.md` 的质量与成本问题。不宣称完整审查六份专题的所有代码。

补充应用：完整 API 使用与跨域保真归 `project-governance-service-api-modeling.md`，按有效结果核成本和受众观测归 `production-readiness.md`，授权变化的时点验证归 `security-architecture.md`；这些是结合现有规则的工程化提炼，不声称上游已完整实现。`../../software-developer/references/clean-code.md` 收敛为职责与语义判断，能力索引只回指该权威，避免把少参数、异常或非空形式当成跨语言禁令。既有三份行为题集增加合法契约、批量恢复、模型转换、成本与权限时效正反例。

专题不吸收项：不照抄云价格、固定利用率/折扣目标、面板数量和刷新频率；不把每个限界上下文固定部署成独立服务，不将目录“当前可售”推定为库存预留成功，不用字段改名证明语义等价，也不把凭证撤销一律解释为全部既有任务立即终止。代码示例、替身与一次隔离实作仅支持其明确验证范围，不证明生产效果或稳定能力提升。

## 已参考的公开来源：软件本质与非标工程问题

- 架构治理讨论的核对来源：`https://zhuanlan.zhihu.com/p/589725351`，赵俊民《关于架构治理一些思考》，页面编辑时间 2022-12-06；`https://zhuanlan.zhihu.com/p/1930324372343718672`，同作者《软件系统工程总览》，页面编辑时间 2026-09-07。2026-09-24 常规抓取失败后，经 Codex in-app Browser 读取标题、作者、编辑时间与正文；图中细节与索引下游文章未逐一核验。只提炼保护约束、工具化执行及工程反馈的讨论方向，落到 `evolutionary-architecture.md` 的“架构治理的持续验证”；不采纳规模或头衔决定能力、质量上限已固定、平台化必然正确、AI 相关代码比例或厂商动机等未验证断言，不复制正文与图。
- Google《Software Engineering at Google》第一章 `https://abseil.io/resources/swe-book/html/ch01.html` 与 DORA `https://dora.dev/capabilities/loosely-coupled-teams/`：2026-09-24 读取时间、规模、取舍、可持续变化和独立测试/交付及度量相关正文，用于校准上述治理的成本、协作和反馈边界；不把架构与 DevOps 对立，不将统计关联写成本项目因果收益，也不以大厂规模或微服务作为默认目标。门禁维护及退役的具体条目是本仓库的工程化规则，不冒充来源原句。
- Martin Fowler 重构定义 `https://martinfowler.com/bliki/DefinitionOfRefactoring.html`：2026-09-24 读取原文定义，只用于区分保持可观察行为的结构调整与替换、迁移、行为修正；不从代码行数判断是否重构或推定收益，不复制原文。
- SEBoK `https://sebokwiki.org/wiki/What_is_a_Model%3F`：2026-09-24 读取 Definition of a Model、Modeling Language 与模型验证相关正文，只采纳按目标选择抽象、模型语义须验证的边界，落到 `project-governance-service-api-modeling.md` 的“业务语义与软件结构”。事实责任、变化与实现反例检查是本仓库的工程化提炼，不声称为来源原句；不采用现实对象与软件实体一一对应、神经网络仿生必然产生智能或实现不再重要的推论，不复制原文或图。
- 来源/读取/应用：`https://mp.weixin.qq.com/s/rIyajlYyWD38ppLJ9bBSbg`；标题：`回到本质：软件到底应该怎么造？`；作者字段：`建国`；页面 `ct` 字段：`1777106205`；读取日期：2026-06-15。已通过移动端微信 UA 公开 HTML 读取标题、作者、meta 描述和正文。应用到 `architecture.md` 的知识表达与工程验证边界，强调架构师要把业务知识落到对象、规则、约束、接口、测试、监控和反馈，不把代码生成速度当成工程质量。
- 来源/读取/应用：`https://mp.weixin.qq.com/s/j1NQJDM7wpOOI9sIi2SLPA`；标题：`高水平工程师都擅长解决“非标问题”`；作者字段：`杨光西`；页面 `ct` 字段：`1781356080`；读取日期：2026-06-15。已通过移动端微信 UA 公开 HTML 读取标题、作者、meta 描述和正文。应用到 `architecture.md` 和 `scenario-routing.md` 的非标工程问题入口，要求先输出问题机制、影响面、证据、关键不确定性、候选方案、最小可逆实验、验证命令和停止条件，再进入 TDD、实现、重构或 GSD/CAD。
- 来源/读取/应用：`https://mp.weixin.qq.com/s/TNz_MRfuAM0tAVlWBOk3yA`；标题：`屎山代码的本质`；作者字段：`井文严`；账号字段：`c++工程应用经验`；页面 `ct` 字段换算为 2026-06-06 09:50:47 Asia/Shanghai；读取日期：2026-07-02。`web.open` 未取得正文，随后通过移动端微信 UA `curl` 公开 HTML 读取标题、作者、账号、页面时间字段和正文。应用到 `SKILL.md` 和 `wind-coding-conventions/references/java-coding-conventions.md` 的体用不混 / 业务与控制分离原则，要求先定业务不变量、状态、规则和决策，再把遍历、查找、异步、回调、线程、IO、协议解析等控制机制收进 helper、适配层、状态机或基础设施。
- 未吸收内容：不复制原文、故事、图片、作者表达、代码示例或标题传播话术；不把外部文章观点写成组织制度、岗位评价、项目事实、执行授权、测试通过、CR 结论或生产审批；不把“回到本质”解释为跳过产品确认、系分、OpenSpec、Harness、测试、发布和回滚；不把业务与控制分离写成固定分层模板、框架选择结论或一律新增抽象，只有控制机制影响业务主线理解或形成稳定复用时才收口。
## 已参考的公开来源：AI Coding 反馈闭环与验证簇
- 来源/读取/应用：`https://mp.weixin.qq.com/s/FwCCJUdAZ2T4RGZMDo_5Fw`；标题：`AI Coding 的反馈闭环：从测试、生产证据到自举验证系统`；作者字段：`证明与计算`；页面 `ct` 字段：`1778945451`；读取日期：2026-06-15。已通过移动端微信 UA 公开 HTML 读取标题、作者、页面时间字段和正文。应用到 `../../software-developer/references/testing.md` 的不变量支撑验证簇，要求把支付、账务、权限、幂等和状态机等高风险事实落到场景测试、属性 / 变形测试、历史回归入口、生产重放样本、有限变异 / 对抗检查、置信度、来源和 CI 分层。
- 未吸收内容：不复制原文、图片、作者表达或标题传播话术；不把测试通过、覆盖率提高、bug 下降、AI 生成测试数量、生产重放、变异测试或对抗测试写成业务正确性事实、项目默认能力、执行授权、CR 结论或生产审批；L5 只作为目标架构，不写成当前已具备能力。
## 已参考的公开来源：架构腐朽与排熵 Loop
- 来源/读取/应用/边界：`https://mp.weixin.qq.com/s/wINKSDQCroWBvf29h567zA`；标题：`深度思考：架构腐朽 & Loop Engineering`；作者字段：`lencx`；账号字段：`浮之静`；读取日期：2026-06-17，2026-06-22 再次读取。`web.open` 未取得正文，随后通过移动端微信 UA `curl` 公开 HTML 读取标题、作者/账号、meta 描述和正文。应用到 `evolutionary-architecture.md` 的 Architecture Entropy Review（架构腐朽与排熵评审），覆盖可删除性、局部推理边界、承重行为、废弃 API / dead path、概念膨胀、事实源分裂、治理自腐、守卫自检、可执行约束 / 可追溯理由链、时间边界三问、复杂度棘轮、熵增仪表、理由保鲜、非对称稳定性、契约测试、灰度/回滚和最小排熵计划；应用到 `architecture.md` 的架构规则执行点与理由链，应用到 `../../software-developer/references/coding-review-deep-dive.md` 的时间边界 CR 检查。AI Native 和产品专家分别吸收 Loop 编排与产品概念生命周期边界。不复制原文、图片、比喻、作者表达或标题传播话术；不把自动扫描、Loop、Checker 或规则检查写成可以自动删除、迁移、重写、合并、测试通过、CR 结论、执行授权或上线审批。
## 已参考的公开来源：架构健康扫描与复杂度热点
- 来源/读取：`https://mp.weixin.qq.com/s/q7aKFiBeldJcjEhZ7v2Smg`；标题：`寻找你代码中的臭味：一个让 AI 帮你嗅出架构腐化的开源 Skill`；作者：`鸟窝`；发布时间：2026-05-28 14:06；读取日期：2026-07-18。`web.open` 未取得正文，随后通过 Chrome UA `curl` 公开 HTML 读取标题、作者、发布时间和正文。
- 来源/读取：`https://mp.weixin.qq.com/s/zCrGpuFddVZU1fum6uFYsQ`；标题：`代码在发臭：一个能"闻"出坏味道的 AI 技能，我拿它扫了最新的开源代码`；作者字段：`鸟窝`；账号字段：`鸟窝聊技术`；发布时间：2026-07-03 15:18；读取日期：2026-08-02。`web.open` 无法打开，随后通过 Codex 应用内浏览器 Playwright 读取标题、作者、账号、发布时间和正文。本文继续指向同一开源实现，只补充真实项目演示和重构后复扫思路。
- 开源实现：`https://github.com/smallnest/goal-workflow`，读取 `master` 分支的 `skills/smell/SKILL.md`；仓库标注 MIT；读取日期：2026-07-18。已核对扫描范围、启发式分类、报告结构、并行探索和快速模式；未安装、未同步、未复制其 Skill 或脚本。
应用记录：
- `scenario-routing.md` 增加最近改动 / diff、指定模块、全仓和仅架构层的范围契约，并把快速体检作为默认强度。
- `../../software-developer/references/coding-review-deep-dive.md` 增加候选信号与确认问题分层、确定性证据优先、跨语言复杂度热点及输出边界。
- `../../software-developer/references/coding-review-deep-dive.md` 增加同范围、同规则复扫的可比性门禁；复扫只作辅助证据，不替代测试、运行证据和独立 Review。
未吸收内容：
- 不吸收固定行数、方法数、参数数阈值，不把启发式命中或工具输出直接写成缺陷、级别或重构处方。
- 不默认启动多 Agent，不照搬外部命令、报告目录、健康分数、数量排行榜、长期路线图或自动重构流程。
- 不复制文章对单个开源项目的统计、扫描结论、图片或路线图，也不把案例展示当成扫描精度和重构收益证明。
- 不把外部文章、开源 Skill 或扫描器的结论写成当前项目事实、CR 准出、测试通过、执行授权或生产审批。
## 已参考的公开来源：软件设计哲学读书笔记组
- 来源/读取/应用：`https://mp.weixin.qq.com/s/gXhOwvKH5t6BxsxcoqUS2w`；标题：`《软件设计的哲学》：复杂性的本质与模块化设计`；账号字段：`深安斯帕克`；作者字段：`南山斯帕克`；页面 `ct` 字段换算为 2026-06-22 10:38:07 Asia/Shanghai；读取日期：2026-06-23。已通过移动端微信 UA `curl` 公开 HTML 读取标题、作者、账号、发布时间和正文。
- 来源/读取/应用：`https://mp.weixin.qq.com/s/J9d5Ws6rIdsATPbT-UutAA`；标题：`《软件设计的哲学》：实践智慧与超越代码的哲学`；账号字段：`深安斯帕克`；作者字段：`南山斯帕克`；页面 `ct` 字段换算为 2026-06-23 07:47:00 Asia/Shanghai；读取日期：2026-06-23。已通过移动端微信 UA `curl` 公开 HTML 读取标题、作者、账号、发布时间和正文。
应用记录：
| 应用位置 | 已吸收内容 |
| --- | --- |
| `SKILL.md` | 补充深模块与信息隐藏原则，要求用简单接口封装复杂度，警惕浅模块、直通方法、直通变量和公共知识泄露。 |
| `architecture.md` | 增加 `5.3.2 深模块与信息隐藏`，把深模块 / 浅模块、信息隐藏、按任务职责分解、设计两次、多文件小改动信号和“长度不是坏味本身，复杂性才是”纳入架构评审。 |
| `wind-coding-conventions/references/java-coding-conventions.md` | 补充复杂度可控、错误处理低层屏蔽 / 高层聚合、谨慎使用“定义错误不存在”、注释先行、命名面向读者和 TDD 后设计质量回看。 |
| `../../software-developer/references/coding-review-deep-dive.md` | 增加复杂性投资检查，识别浅模块堆叠、直通包装、信息泄露、多文件小改动、战术 AI 代码和 Classitis。 |
| `wise-agent/SKILL.md`、`references/delivery-execution-control.md` | 在产研协同 中增加复杂度投资门禁，要求 AI 生成代码不能只追求测试变绿、PR 变多或代码更短，必须检查理解成本和维护成本。 |
| `README.md`、`scripts/validate-trigger-paths.py` | 补充公开来源记录和防漂移断言。 |
未吸收内容：
- 不复制文章原文、书籍内容、案例、标题传播话术、作者表达或可能受版权保护的材料。
- 不把读书笔记当作 `A Philosophy of Software Design` 官方标准、团队制度、执行授权、测试通过、CR 结论或生产审批。
- 不把“定义错误不存在”解释为吞异常、隐藏资金 / 权限 / 状态机 / 一致性 / 安全 / 审计风险，必须只用于有明确业务语义和测试保护的场景。
- 不把 TDD 反思写成反对测试；测试通过后仍要回看设计是否降低复杂度。
- 不把 AI 生成代码默认判为错误；只把浅模块、直通包装、重复公共知识、AI 注释噪声和只为过测试的实现作为需要设计 / CR 复核的信号。
## 已参考的公开来源：Ponytail 最小正确实现
Ponytail Codex 插件：`https://github.com/DietrichGebert/ponytail`。2026-06-23 通过 Codex marketplace 安装 `ponytail@ponytail` 4.7.0，已读取 manifest、两个 skill 和 lifecycle hooks；manifest 标注 MIT，能力为 Instructions 和 Lifecycle hooks。
应用到 `SKILL.md`、`wind-coding-conventions/references/java-coding-conventions.md`、`../../software-developer/references/coding-review-deep-dive.md` 和 `evolutionary-architecture.md`：只吸收最小正确实现、复用已有代码 / 标准库 / 平台原生 / 已安装依赖、过度设计专项 CR 和可删除复杂度候选；不复制插件内容、命令或 hook，不把 lifecycle hook 写成默认行为，也不把“少写”写成删除必要校验、错误处理、安全/权限/资金兜底、可访问性、持久化意图、幂等、审计或测试的理由。
## 已参考的公开来源：工程实践仓库
### google/eng-practices
- 来源：`https://github.com/google/eng-practices`
- 公开页面：`https://google.github.io/eng-practices/`
- 读取日期：2026-05-27
- 读取状态：GitHub 仓库公开可读；目录树显示公开内容集中在 `review/` 下的 Code Review Guidelines、Reviewer Guide、Change Author Guide 和 emergencies 文档。
- 许可证：仓库 README 声明文档使用 CC-BY 3.0；本仓库只保留提炼后的规则和来源链接，不复制大段原文。
已读取文件：`README.md`、`review/reviewer/standard.md`、`review/reviewer/looking-for.md`、`review/reviewer/navigate.md`、`review/reviewer/speed.md`、`review/reviewer/comments.md`、`review/reviewer/pushback.md`、`review/developer/cl-descriptions.md`、`review/developer/small-cls.md`、`review/developer/handling-comments.md`、`review/emergencies.md`。
应用记录：`README.md` 记录 CC-BY 3.0 来源边界；`../../software-developer/references/coding-review-deep-dive.md` 吸收代码健康、评论分级、争议处理、Review 导航和范围说明；`../../software-developer/references/workflow.md` 吸收自包含小变更、测试随变更、提交/PR 说明质量；`production-readiness.md` 吸收紧急变更边界；`scripts/validate-trigger-paths.py` 增加防漂移断言。
未吸收内容：
- 不把 `google/eng-practices` 扩展为完整架构设计、DDD、分布式一致性、安全架构或生产韧性方法论。
- 不复制 Google 内部术语、示例、组织流程、评审时效数字或只适用于 Google 工具链的表达。
- 不引入外部脚本、GitHub Action、站点构建配置或仓库运行逻辑。
## 已参考的公开来源：架构文章
### 微信公众号文章：软件架构别再瞎设计了
- 来源：`https://mp.weixin.qq.com/s/oZEUWEWEbuKfsafgFOcr8w`
- 标题：`软件架构别再瞎设计了！真正靠谱的架构，从来都是业务用例说了算`
- 公众号：`Linux学`
- 作者：`红煜`
- 发布时间：2026-04-30 07:00
- 读取日期：2026-05-28
- 读取状态：`curl` 返回微信“环境异常”验证页；后续使用 Playwright + 本机 Chrome 成功读取标题、公众号、作者、发布时间和正文。
- 许可证：未见明确复用许可证；本仓库只保留来源链接、读取状态、可迁移方法和吸收边界，不复制原文、图片或作者表达。
应用记录：
| 应用位置 | 已吸收内容 |
| --- | --- |
| `architecture.md` | 在架构评审关注点中补充“核心业务用例、主干流程和验收场景是否先于技术栈、分层、服务拆分和扩展点被定义”；在常见反模式中补充“技术先行架构”。 |
| `fixtures/skill-eval/prompt-cases.json` | 增加架构师正例，验证面对“先定微服务、缓存、MQ、分层”等技术栈先行提示时，技能是否能拉回业务用例、闭环、变化频率和验收场景。 |
未吸收内容：
- 不把文章的宣导性表述、情绪化标题、段落结构或营销语言写入 Skill。
- 不把“业务用例驱动”绝对化为唯一架构约束；正式架构仍必须同时考虑质量属性、团队能力、合规安全、遗留系统、发布运维和可验证性。
- 不新增独立方法论 reference；当前内容与 `architecture.md`、`diagram-output.md` 中“从业务和用例推导技术骨架”的原则一致，只做反模式命名和评审强化。
### 微信公众号文章：Clean Architecture 整洁架构
- 来源：`https://mp.weixin.qq.com/s/7zj5v-B_-fClCYyR3SnMLA`
- 标题：`Clean Architecture 整洁架构`
- 账号：`智氪AI`
- 发布时间：2026-06-03 09:00:00 Asia/Shanghai
- 读取日期：2026-06-03
- 读取状态：已通过移动端微信 UA 公开 HTML 读取标题、账号、发布时间和正文；本轮未执行 Playwright 等价浏览器取证，正文抽取仅用于结构化提炼，不归档文章全文到仓库。
- 许可证：未见明确复用许可证；本仓库只保留来源链接、读取状态、可迁移方法和吸收边界，不复制原文、图示、比喻、表格或作者表达。
应用记录：
| 应用位置 | 已吸收内容 |
| --- | --- |
| `../../software-developer/references/clean-code.md` | 补充 Clean Architecture 以依赖规则为核心的诊断段，明确层数可变、依赖方向不可逆、内层定义 port、外层实现 adapter、Entities 与 DDD Entity 不机械等同。 |
| `../../software-developer/references/coding-review-deep-dive.md` | 增加“伪 Clean 分层”“端口倒置失败”和“Clean Architecture 反向依赖”坏味，要求 Review 看源代码依赖、端口位置和容器外可测试性。 |
| `../../software-developer/references/testing.md` | 增加 Clean Architecture 核心业务与用例测试形态，强调业务规则和用例流程应能不启动数据库、Web 容器或真实 SDK 被验证。 |
| `project-governance-codebase-and-modules.md` | 强化 Wind 模块中的依赖规则落点：`core/biz` 定义 port 和业务契约，`infrastructure` 提供 adapter，不机械套四层模板。 |
| `architecture.md` | 在架构评审问题中补充源代码依赖方向、端口位置、adapter 边界和核心业务可测试性检查。 |
| `README.md` | 新增公开来源记录，说明只吸收依赖规则、依赖反转、业务规则/用例规则分离和可测试性诊断。 |
| `scripts/validate-trigger-paths.py` | 增加关键字符串断言，防止来源记录和 Clean Architecture 诊断规则漂移。 |
未吸收内容：
- 不把 Clean Architecture 固化为必须四层、固定目录名或一套唯一模块模板。
- 不复制文章原文、图示、比喻、表格、标题传播话术或作者表达。
- 不把文章中的示例技术栈、数据库、框架或外部工具写成项目默认选择。
- 不用 Clean / Hexagonal / Onion 的术语争论替代项目本地依赖方向、端口契约、测试和静态扫描。
- 不把“业务逻辑在 Use Case 层”理解为所有业务规则都必须塞进应用服务；稳定领域规则仍应回到领域模型、值对象或领域服务。
## 已参考的公开来源：架构验证方法组
### 业务驱动架构与验证公开来源组
- 读取日期：2026-05-28
- 读取状态：已通过公开网页、官方文档或 Markdown 输出读取正文/页面元数据；`Use-Case 2.0` 官方站点本轮 `curl` 返回 Cloudflare 阻断页，未作为已吸收来源；SEI `Quality Attribute Workshop` 旧直链返回 404，未作为已吸收来源。
- 许可证：SEI、Microsoft Learn、AWS Docs、Dan North 站点未在本轮复用原文；Impact Mapping 站点页脚声明站点内容在未另行说明时使用 CC-BY 4.0。本仓库只保留来源链接、结构化提炼和归因边界，不复制外部正文、图片、示例、模板或脚本。
已读取来源：
- SEI Architecture Tradeoff Analysis Method Collection：`https://www.sei.cmu.edu/library/architecture-tradeoff-analysis-method-collection/`。公开页面说明 ATAM 用于围绕质量属性目标评估软件架构。
- Microsoft Azure Architecture Center《Use domain analysis to model microservices》：`https://learn.microsoft.com/en-us/azure/architecture/microservices/model/domain-analysis`。2026-02-23 文档；已读取 Markdown 输出，公开内容用于参考业务域分析、业务能力、限界上下文、统一语言、领域模型和服务边界。
- AWS Well-Architected Framework REL03-BP02：`https://docs.aws.amazon.com/wellarchitected/latest/framework/rel_service_architecture_business_domains.html`。公开内容用于参考围绕业务域和功能定义服务、用限界上下文隔离业务逻辑、按领域差异定义可靠性要求，以及避免按 UI、middleware、database 等技术域组织服务。
- Dan North《Introducing BDD》：`https://dannorth.net/blog/introducing-bdd/`。公开内容用于参考业务价值、行为、故事模板、场景和 Given / When / Then 验收标准如何连接需求、测试和实现。
- Impact Mapping 官方图书页：`https://www.impactmapping.org/book.html`。公开内容用于参考目标、参与方、行为影响和交付物之间的验证链路；具体产品侧交接矩阵以 `product-architecture-expert/references/source-map.md` 和 `product-architecture-methodology.md` 为准，本技能只吸收架构承接所需的追踪边界。
- NASA SWE-052 Bidirectional Traceability：`https://swehb.nasa.gov/x/AwIfBg`。公开内容用于参考需求、设计、代码和测试之间的双向追踪；本仓库只吸收追踪 ID 和验证资产映射，不复制 NASA 流程或表述。
- arc42 Template Overview：`https://arc42.org/overview`。公开内容用于参考架构文档的上下文、构建块、运行时、部署、决策、质量和风险视图；本仓库只吸收设计视图清单，不复制模板正文。
- C4 Model Diagrams：`https://c4model.com/diagrams`。公开内容用于参考 System Context、Container、Component、Code、Dynamic、Deployment 等架构图层次；本仓库只吸收“按需列出设计视图”的检查项，不复制图示。
- ISO/IEC 25010 质量模型公开摘要：`https://iso25000.com/index.php/en/iso-25000-standards/iso-25010`。公开内容用于参考质量属性分类；本仓库只吸收质量属性场景表的提示，不复制标准文本。
- 微信公众号文章《所有的技术架构，本质上都是业务架构》：`https://mp.weixin.qq.com/s/4mOd-ZbtE-J6O-aDPOSUQg` 与《兑现那个问题“产品需要做什么”》：`https://mp.weixin.qq.com/s/dHXUnZI6rVGYqpyqPnjo4w`。作者字段均为 `大象无棱`，页面时间字段分别为 2026-04-25 09:32 与 2026-06-10 09:11 Asia/Shanghai；2026-06-11 首篇通过移动端微信 UA `curl` 公开 HTML 读取标题、作者、发布时间和正文，第二篇普通 `curl` 返回微信验证页，随后通过 Codex in-app Browser 的 Playwright 接口读取标题、作者、发布时间和正文；公开内容用于参考 `architecture.md` 的技术架构服务业务架构、业务同质性、技术平台不是产品和复制成本门禁，`product-architecture-methodology.md` 的价值 / 成本函数，以及 AI Native 生命周期的 GSD/CAD 准入；不复制原文、故事经历、比喻、图片、作者表达或标题传播话术，不把文章观点写成组织制度、客户事实、合规结论、架构批准或 Execution Grant。
应用记录：
| 应用位置 | 已吸收内容 |
| --- | --- |
| `README.md` | 新增业务驱动架构与验证来源组，保留来源链接和不复制边界。 |
| `architecture.md` | 补充质量属性场景化，把业务 driver、触发条件、受影响资产、期望响应、度量验收和架构取舍作为架构评审门禁；补充业务域/限界上下文驱动边界和质量属性口号化反模式。 |
| `product-design.md` | 补充业务驱动验证闭环和业务驱动验证到 TDD 映射矩阵，把目标、参与方、行为、对象/规则、业务域、质量属性和验收示例追踪到工程证据、失败测试、监控数据和人工确认门禁。 |
| `system-analysis-template.md` | 补充产品语义输入追踪 ID、设计视图清单、业务驱动追踪 ID、质量属性场景表和业务驱动验证承接 ID。 |
| `scenario-routing.md` | 强化 PRD/产品方案到系统设计路径，要求业务 driver 先转成服务/模块边界和质量属性场景。 |
| `../../software-developer/references/testing.md` | 补充业务驱动验证进入 TDD 前的可代码化、可观测化和可评审化归类，避免把业务确认、合规确认或运营验收强行写成单元测试。 |
| `fixtures/skill-eval/prompt-cases.json` | 继续使用业务驱动系统设计、业务驱动验证到 TDD 映射、页面/模块先行纠偏和验收种子交接 fixture 验证触发。 |
未吸收内容：
- 不把 ATAM、DDD、BDD、Impact Mapping 或云厂商 Well-Architected 条目写成单一强制流程；项目设计仍以本地业务事实、现有系统、团队能力、生产约束和用户授权为准。
- 不复制外部示例、图、模板、代码、工作坊材料或站点资产。
- 不把云厂商服务建议等同于非云项目或 Wind 项目族的技术选型结论。
## 已参考的公开来源：架构原则与复杂度文章
### 微信公众号文章：架构设计三原则
- 来源：`https://mp.weixin.qq.com/s/wc3xeSbBqb6ktEDz2ZuK7g`
- 标题：`架构8：架构设计三原则`
- 公众号：`泛终端操作系统`
- 作者：`开心就好TF`
- 发布时间：2026-05-18 18:06
- 读取日期：2026-05-28
- 读取状态：已通过移动端微信 UA 公开 HTML 读取标题、公众号、作者、发布时间和正文；随后使用本机 Chrome headless 作为等价浏览器自动化读取到同一页面 DOM 与正文。
- 许可证：未见明确复用许可证；本仓库只保留来源链接、读取状态、可迁移方法和吸收边界，不复制原文、案例、图片、代码示例或作者表达。
应用记录：
| 应用位置 | 已吸收内容 |
| --- | --- |
| `architecture.md` | 将“合适、简单、演化”落成架构决策和评审规则：方案必须匹配当前人力、技术积累、业务规模、运行约束和验证成本；新增组件和抽象要评估结构复杂度、逻辑复杂度、故障面和排障成本；演进式设计应给出当前最小稳定结构、复审触发条件和下一阶段路径。 |
| `README.md` | 新增公开参考来源记录，说明只吸收架构原则、复杂度评审和演进式设计边界。 |
| `scripts/validate-trigger-paths.py` | 增加关键字符串断言，防止架构原则和来源记录漂移。 |
未吸收内容：
- 不复制文章中的公司案例、比喻、可用性计算代码、输出示例、总结段落或原文表达。
- 不把三原则写成替代性完整架构方法论；正式架构仍必须结合业务 driver、质量属性、安全合规、生产约束、团队能力和验证证据。
- 不把“合适、简单、演化”理解为拒绝复杂架构；当业务规模、风险、合规、安全或运行证据真实触发时，仍应通过 ADR、测试、压测、监控、迁移和发布门禁升级架构形态。

### 微信公众号文章：什么是好的系统设计（译）
- 来源：`https://mp.weixin.qq.com/s/o4qoBL61AG87-qjbsYichQ`
- 标题：`什么是好的系统设计（译）`
- 公众号：`木栖迟`
- 读取日期：2026-08-27
- 读取状态：已通过公开 HTML 读取标题、作者和约 8,028 字符正文；文中引用的英文原文 `https://www.seangoedecke.com/good-system-design` 本轮 DNS 不可达，未独立核验翻译与原文差异。
- 许可证：未见明确复用许可证；只保留来源链接、结构化提炼和应用边界，不复制译文、原文、图片或作者表达。
应用记录：
| 应用位置 | 已吸收内容 |
| --- | --- |
| `architecture.md` | 新增 `5.2.2 状态源与热路径优先`，并在可靠性段补充按业务语境选择 `fail-open` / `fail-closed`、记录异常决策分支与原因；要求说明状态写入 Owner、热路径证据、同步/异步边界、API 与事件的使用理由，以及新增节点和边的故障面、观测、回滚和复审条件。 |
| `fixtures/skill-eval/prompt-cases.json` | 扩充 `senior-should-push-back-tech-first-architecture` 的期望处理，覆盖状态源、热路径、后台任务、事件理由和复杂度取舍。 |
| `fixtures/skill-eval/senior-system-design-principles-behavior-cases.json` | 建立 5 个行为 contract，覆盖状态/热路径、同步/后台、API/事件/缓存、重试/幂等/失败模式和异常决策观测。历史轮次 `senior-article-final-blind-20260827-r2` 报告为 candidate weighted score `4.9`（baseline `4.3`）、blockers `0`；2026-09-01 因 `adr-and-tradeoff.md` 源集变化，原 responses / scores 只作历史证据并退出 active gate，重新采集、盲评与独立复核前当前仅为 cases-only。 |

`senior-system-intervention-behavior-cases.json` 同样因共享 `adr-and-tradeoff.md` 变化而退出 active gate；原 post-promotion responses / scores 只作历史证据，不证明当前 ADR 契约下的行为。

`senior-adr-governance-behavior-cases.json` 以 cases-only 方式覆盖 ADR 准入、Owner 拒绝、双向替代、冲突裁决、并发命名和写入授权。它只固定当前预期，未执行 baseline/candidate 重复采集与独立盲评，不声称行为改善。
未吸收内容：
- 不把“状态组件越少越好”、读副本、缓存克制、事件少用、限流 fail-open 或固定响应时延写成无条件规则；仍需按业务不变量、数据一致性、流量、风险和运行证据裁决。
- 不把文章中的数据库、队列、缓存、事件、Rails、Redis、Kafka 示例、性能数字或作者经验写成项目事实、架构准入、生产 SLO 或技术选型结论。
- 不把文章译文替代现有 `architecture.md`、`distributed-consistency.md`、`production-readiness.md` 和项目源码/运行证据；真实变更仍需对应测试、监控、回滚和 Owner 确认。

### 微信公众号文章：架构师底层思维能力要求
- 来源：`https://mp.weixin.qq.com/s/Veb3P2ug8XVmyBFmIoDJ7Q`
- 标题：`架构师底层思维能力要求-这7种尽早练习`
- 公众号：`面汤放盐`
- 作者：`面汤放盐-uzong`
- 发布时间：2026-04-10 14:42
- 读取日期：2026-05-28
- 读取状态：已通过移动端微信 UA 公开 HTML 读取标题、公众号、作者、发布时间和正文；随后使用本机 Chrome headless 作为等价浏览器自动化读取到同一页面 DOM 与正文。
- 许可证：未见明确复用许可证；本仓库只保留来源链接、读取状态、可迁移方法和吸收边界，不复制原文、图片、书籍推荐、排版结构或作者表达。
应用记录：
| 应用位置 | 已吸收内容 |
| --- | --- |
| `architecture.md` | 在架构师定位中补充底层思维能力表：抽象、逻辑、结构化、批判、成长型、复盘、数据，并把它们转成架构设计、Review、诊断和生产风险判断中的落点与常见误区。 |
| `README.md` | 新增公开参考来源记录，说明只吸收底层思维能力框架和架构判断落点。 |
| `scripts/validate-trigger-paths.py` | 增加关键字符串断言，防止底层思维能力表和来源记录漂移。 |
未吸收内容：
- 不复制文章图片、排版结构、推荐书目、表情符号、原文段落或作者口吻。
- 不把七种思维写成新的完整方法论或评价个人能力的标签；只作为架构师执行设计、Review、诊断和复盘时的判断框架。
- 不把成长型思维、复盘思维或数据思维泛化为用户画像、个人长期偏好或 Skill 自我改进证据。
### 微信公众号文章：软件复杂性的本质是通信复杂性
- 来源：`https://mp.weixin.qq.com/s/1MbijKDxD2B4wa1E9QTnAw`
- 标题：`软件复杂性的本质是通信复杂性`
- 公众号：`高盛盛`
- 作者：`高盛盛`
- 发布时间：2026-03-30 19:31
- 读取日期：2026-05-29
- 读取状态：已通过移动端微信 UA 公开 HTML 读取标题、公众号、作者、发布时间和正文；随后使用本机 Chrome headless 作为等价浏览器自动化读取到同一页面 DOM 与正文。
- 许可证：未见明确复用许可证；本仓库只保留来源链接、读取状态、可迁移方法和吸收边界，不复制原文、图片、SVG 插图、案例段落或作者表达。
应用记录：
| 应用位置 | 已吸收内容 |
| --- | --- |
| `architecture.md` | 补充通信复杂度视角：把架构复杂度落到节点、边、状态传播和可观测性；强调技术选型通常转移复杂度而非消灭复杂度；将解耦、抽象、治理转成边密度、复合节点、环路/隐式状态治理检查；补充通过明确假设删除节点或边的取舍记录。 |
| `scenario-routing.md` | 在技术选型和新依赖组合场景中补充关键节点/通信边、复杂度转移、隐藏状态、观测入口和退出策略。 |
| `adr-and-tradeoff.md` | 在 ADR 模板和取舍维度中补充复杂度位置、关键通信边、隐藏状态、观测入口、退出策略和复审触发条件。 |
| `review-and-output-templates.md` | 在架构方案模板中补充通信复杂度字段，使正式方案能说明关键节点/边、状态传播、隐藏边和复杂度转移。 |
| `product-design.md`、`../../software-developer/references/testing.md` | 补充通信复杂度与业务驱动架构、TDD 的桥接：业务目标、用例和验收示例用于判断节点/边是否必要；测试、观测和评审门禁用于证明关键边上的业务事实、状态传播和失败语义。 |
| `ai-assisted-engineering.md` | 在 OpenSpec 和 AI 生成代码审查中补充隐藏通信边、工具调用、上下文传递、异步任务和重试链路的可追踪、可观测、可复现要求。 |
| `knowledge-graph.md`、`skill-tree-architecture-design.md` | 补充导航和能力地图入口，让通信复杂度可从架构取舍、框架/SDK/Agent 编排和图形表达任务中被发现。 |
| `diagram-output.md` | 补充通信复杂度图形检查：节点责任、边语义、边过密/依赖环、隐藏边、状态传播和故障传播需要在架构图中可见或拆图表达。 |
| `scripts/validate-trigger-paths.py` | 增加关键字符串断言，防止通信复杂度视角、业务驱动/TDD 桥接、图形检查和来源记录漂移。 |
未吸收内容：
- 不复制文章正文、SVG 插图、示例段落、产品对比、作者表达或排版结构。
- 不把 Kolmogorov 复杂性解释扩展为本 Skill 的复杂度理论基础；本仓库只吸收可迁移的架构评审视角和检查项。
- 不把“通信复杂性”绝对化为软件复杂度的唯一来源；正式架构仍必须同时考虑业务语义、领域不变量、数据质量、组织协作、合规安全、生产风险和演进历史。
- 不把文章中的具体框架或工具例子写成产品选型结论；外部框架、Agent 编排、SDK 和工作流工具仍需按项目事实、可观测性、调试成本和维护责任单独评估。
- 系统生长顺序与生命化架构组：微信文章《软件工程最大的 Bug：我们把系统生长顺序做反了》：`https://mp.weixin.qq.com/s/YM0BI6tCXLpwEf8hZuYvYA`；《为什么优秀架构越来越像生命？》：`https://mp.weixin.qq.com/s/95YFNicYQnDRt9SZHrpKnQ`。作者/账号均为 `霍旭东` / `ThinkingInDev`，页面时间字段为 2026-06-08 20:19:14 与 2026-06-09 07:00:00 Asia/Shanghai；2026-06-11 首篇 `web.open` 未取得正文，随后两篇均通过移动端微信 UA `curl` 公开 HTML 读取标题、作者、发布时间和正文。公开内容用于参考系统 DNA、核心不变量、状态流转、边界、演化规则和事故沉淀式架构，以及复杂系统分化、事件驱动协作、失败可恢复、可观测性、自治/协作平衡；落到 `architecture.md`、`system-analysis-design.md`、`README.md`、AI Native / 产品专家 source-map 与 `scripts/validate-trigger-paths.py`。未吸收原文、图片、比喻、标题传播话术、作者表达或“数字生命”推测；不把生命类比写成架构标准，不把文章观点写成组织制度、项目事实、技术选型结论或执行授权。
### 微信公众号文章：问题核心诊断与变化治理组
- 来源：微信公众号文章《欲读经典，先开心门》：`https://mp.weixin.qq.com/s/qWIVEdD5uSLAQXP7nh1ckA`、《产品的创新｜需求是无止境的吗？》：`https://mp.weixin.qq.com/s/ld3ZqgNL_wJcOCUQz6em2Q`、《一阖一辟谓之变，往来不穷谓之通｜变通》：`https://mp.weixin.qq.com/s/H6dCG9d_RTBHLlKKtMse_Q`、《如何抓住问题的核心？》：`https://mp.weixin.qq.com/s/AMdz3s4GEPDgNibPlq8_2g`。账号字段为 `心性之学`，后三篇作者字段为 `复闲`，页面时间字段分别为 2025-11-21 10:23:51、2025-01-09 05:02:37、2025-05-06 02:29:50、2025-12-19 19:13:26 Asia/Shanghai；2026-06-12 本轮未执行 Playwright 等价浏览器取证，随后通过移动端微信 UA `curl` 公开 HTML 读取标题、作者、发布时间和正文；补充记录：四篇文章均已通过移动端微信 UA `curl` 公开 HTML 读取标题、账号、作者线索、页面时间字段和正文 / meta 正文，其中首篇正文主体来自页面 meta / JS 描述字段。公开内容用于参考反幻觉证据边界、产品概念定名、需求止损、变化治理中的定向、定性、定位、定量顺序，以及整体 / 系统 / 科学和病 / 证 / 症式工程问题分层。应用记录：`architecture.md` 落成 `1.2 问题核心诊断` 与 `5.11 四定变化治理`，`SKILL.md` 落成“先抓病机再开药方”，AI Native 和产品专家分别落成 Round 0D、概念定名与需求止损，README 和 validator 保留来源及防漂移断言。未吸收内容：不复制原文、经典引文、医学/文化判断、图片、标题传播话术或作者表达；不把传统文化、医学类比或个人修习语境写成架构标准、项目事实、合规结论、生产审批或 Execution Grant；不把“病 / 证 / 症”变成医学诊断；不替代源码、测试、监控、用户确认、合规确认或生产事实核验。
### 微信公众号文章：DDD、开发原则与架构取舍组
- 读取日期：2026-06-03
- 读取状态：三篇文章均已通过移动端微信 UA 公开 HTML 读取标题、账号、作者、发布时间和正文；本轮未执行 Playwright 等价浏览器取证，正文抽取仅用于结构化提炼，不归档文章全文到仓库。
- 许可证：未见明确复用许可证；本仓库只保留来源链接、读取状态、可迁移方法和吸收边界，不复制原文、表格、代码示例、图示、参考资料列表或作者表达。
- 微信公众号文章《用了 DDD 还是写不好业务代码？因为你把它当成了架构模式》：`https://mp.weixin.qq.com/s/3A5SAp1Dzw8s3sECM2SNhQ`。账号/作者为 `智氪AI`，发布时间为 2026-06-02 09:00:00 Asia/Shanghai；公开内容用于参考 DDD 战略设计/战术设计、通用语言、限界上下文、上下文映射、防腐层、聚合边界、Repository 语义和应用服务职责。Playwright 未在本轮执行；公开 HTML 中可读取到标题、作者、发布时间和正文。
- 微信公众号文章《7 条开发原则你都知道，但一条都用不对》：`https://mp.weixin.qq.com/s/zJphqS80r3fg_wLXHaFmHQ`。账号/作者为 `智氪AI`，发布时间为 2026-06-01 09:00:00 Asia/Shanghai；公开内容用于参考 DRY、KISS、YAGNI、POLA、Boy Scout Rule、Fail Fast 和 SoC 的判断问题、原则冲突和 CR 表达。Playwright 未在本轮执行；公开 HTML 中可读取到标题、作者、发布时间和正文。
- 微信公众号文章《学了那么多软件架构，现实工作我们该怎么权衡》：`https://mp.weixin.qq.com/s/e1ft2s2Js8K0Zaw6PNfYMQ`。账号/作者为 `智氪AI`，发布时间为 2026-06-01 09:00:00 Asia/Shanghai；公开内容用于参考 DDD、Clean/Hexagonal/Onion、Microservices/SOA、CQRS/Event Sourcing、PACELC/BASE/FLP、12-Factor/Reactive 的收益、代价、前置条件和取舍框架。Playwright 未在本轮执行；公开 HTML 中可读取到标题、作者、发布时间和正文。
应用记录：`architecture.md` 补充 `5.10 架构风格取舍框架`、DDD 战略设计/战术设计分层和常见误读；`../../software-developer/references/clean-code.md` 补充 `1.1 开发原则判断框架`、原则冲突和 Review 表达；`../../software-developer/references/coding-review-deep-dive.md` 补充领域语言判断、DDD 战略缺失、Repository 退化 DAO、原则误用、架构风格误用和原则误用 CR 提示；`README.md` 记录公开参考来源；`scripts/validate-trigger-paths.py` 增加防漂移断言。
未吸收内容：不复制文章原文、表格、代码示例、图示、参考资料列表、标题传播话术、作者表达或具体排版结构；不把 DDD、Clean、微服务、CQRS、Event Sourcing、12-Factor 或 Reactive 写成默认架构套餐；不把 DDD 术语当作命名装饰；不把 DRY、KISS、YAGNI 等原则名直接写成 Review 结论；不把微信公众号文章当作官方标准、法规、安全基线、云产品、SDK/API 或生产上线依据。
## 已参考的公开来源：AI 辅助画图与架构图
### AI 辅助画图与架构图公开来源组
- 读取日期：2026-06-01；追加读取日期：2026-06-07、2026-08-18
- 读取状态：微信公众号文章《架构师必备--让AI画架构图》已通过移动端微信 UA 公开 HTML 读取标题、作者/账号、发布时间和正文；本机 Chrome headless 等价浏览器尝试返回异常，未作为正文来源。微信公众号文章《如何让 AI 画出高质量架构图，一个Skill搞定》2026-06-07 普通 `curl` 返回微信环境异常验证页；本地 Node Playwright 包不可用，未新增依赖；随后通过移动端微信 UA 公开 HTML 读取标题、作者、发布时间和正文。微信公众号文章《开源技能show-me：让AI编码输出一目了然》2026-08-18 常规网页读取未取得正文，随后通过 Codex in-app Browser 读取标题、作者、发布时间和正文，并核验上游 `humanlayer/skills` 的固定 commit 与 `show-me/SKILL.md`。C4 Model 与 arc42 沿用“业务驱动架构与验证公开来源组”的既有读取记录，本轮只补充图形化应用；draw.io 官方页面已通过公开 HTML 读取正文。
- 许可证：C4 Model 页面声明站点和示例图使用 CC-BY 4.0；`humanlayer/skills` 上游仓库使用 MIT；arc42、draw.io 与微信文章本轮不复用原文、模板、图示或站点资产。本仓库只保留来源说明、结构化提炼和归因边界。
已读取来源：
- 微信公众号文章《架构师必备--让AI画架构图》：`https://mp.weixin.qq.com/s/_oR0ycOVQBX9PNkwDspFOg`。作者/账号为 `方兴集`，发布时间为 2026-04-30 16:28:31；公开内容用于参考 AI + draw.io 的自然语言生成、文档转图、图像参考、版本历史、可编辑 draw.io XML 和本地模型/凭据边界。
- 微信公众号文章《如何让 AI 画出高质量架构图，一个Skill搞定》：`https://mp.weixin.qq.com/s/tE0kfJ2ZHeGGz6xCgEp3Zg`。2026-06-07 普通 `curl` 返回微信环境异常验证页；本地 Node Playwright 包不可用，未新增依赖；随后通过移动端微信 UA 公开 HTML 读取标题、作者、发布时间和正文，页面作者字段为 `Davon Dong`，既有账号线索保留 `日积月码`，页面时间字段为 2026-05-12；公开内容用于参考陌生代码库先形成架构描述、再生成可编辑架构图、并通过组件和连接关系迭代校验的图形化理解工作法。
- 微信公众号文章《开源技能show-me：让AI编码输出一目了然》：`https://mp.weixin.qq.com/s/UGHABPzqpNNgfPSa82fbCQ`；上游 `humanlayer/skills` 固定版本：`https://github.com/humanlayer/skills/blob/6ab9013a10c28f5046f7f999549cd5328a0b30d7/plugins/show-me/skills/show-me/SKILL.md`。文章作者字段为 `dexhorthy`、账号为 `登链造物`，页面发布时间为 2026-08-14 18:30；2026-08-18 常规网页读取未取得正文，随后通过 Codex in-app Browser 读取标题、作者、发布时间和正文，并核验上游 commit `6ab9013a10c28f5046f7f999549cd5328a0b30d7`、`SKILL.md` 与 MIT 许可。公开内容用于参考“先判断局部代码问题，再从伪代码、调用树、组件树、浅文件树、类型/签名、差异视图或正式图形中选择最小表达”；上游未附脚本、validator 或行为评测。
- C4 Model Diagrams：沿用上文既有来源记录，公开内容用于参考 System Context、Container、Component、Code、Dynamic、Deployment 等图形视图，以及按不同 zoom level 面向不同读者讲不同故事。
- arc42 Template Overview：沿用上文既有来源记录，公开内容用于参考架构文档中的 Introduction & Goals、Constraints、Context & Scope、Solution Strategy、Building Block View、Runtime View、Deployment View、Quality Requirements、Risks & Technical Debt 等视图。
- draw.io 官方 GitHub 集成文档：`https://www.drawio.com/docs/integrations/github/`。公开内容用于参考可编辑图文件和源码/文档同库维护、GitHub 权限边界和文件大小提示。
应用记录：
| 应用位置 | 已吸收内容 |
| --- | --- |
| `diagram-output.md` | 新增 AI 辅助可编辑图治理，要求先给出图形 brief，按业务上下文、容器/应用、组件、运行时交互、部署、数据/消息和观测分层拆解；保留 SVG、draw.io XML、Mermaid 或生成脚本等可编辑源；检查敏感信息、版权边界、远程资源、错误连线、异常路径、颜色语义和文本溢出。 |
| `diagram-output.md` | 新增陌生代码库图形化理解包，要求只读提取组件、入口、启动顺序、认证权限、外部系统、数据/消息/状态流、源码锚点和未确认连接，再判断能否进入实现或 CR。 |
| `diagram-output.md` | 新增轻量结构表达选择：局部代码解释、重构预览或小范围 Review 优先使用伪代码、调用树、组件树、浅文件树、类型/签名草图或前后差异视图；复杂协作继续进入正式图形路由。 |
| `wise-agent/references/engineering-governance.md` | 补充 AI Native Harness 对图形化理解 brief 的调度要求，避免陌生代码库或多模块变更只靠文字总结进入实现。 |
| `skill-tree-platform-leadership-ai.md` | 在技术表达与图文能力中补充 AI 辅助画图只是可编辑草案，架构师仍需校验视图层级、节点责任、箭头语义、敏感信息、版权边界和工程验证闭环。 |
| `README.md` | 新增公开参考来源记录，说明只吸收 AI + draw.io、C4、arc42、draw.io 官方文档中的通用方法和治理边界。 |
| `scripts/validate-trigger-paths.py` | 增加关键字符串断言，防止 AI 辅助可编辑图治理、来源记录和图形能力入口漂移。 |
未吸收内容：
- 不复制微信文章示例图、提示词、项目安装说明、工具宣传语、截图、作者表达或具体工具链配置；不安装《如何让 AI 画出高质量架构图，一个Skill搞定》中提到的外部 Skill。
- 不安装或新建同名 `show-me` Skill，不复制其原文、截图、示例或命令，不默认生成或打开 HTML，也不把轻量表达写成正确性、Review 效率或本项目收益已获证明。
- 不把 next-ai-draw-io、draw.io、Mermaid、SVG 或 `$fireworks-tech-graph` 的生成结果写成架构质量结论；架构质量仍需回到业务目标、模块边界、接口契约、数据、测试、监控、发布和回滚。
- 不默认把内部文档、代码、客户资料、生产配置或密钥上传到云端 AI 画图工具；涉及 API Key、OAuth 或仓库访问时必须说明数据边界、凭据边界、联网行为和写入范围。
- 不复制 C4、arc42 或 draw.io 的图示、模板、品牌资产、站点样式或完整流程；只吸收视图选择、文档结构和版本化治理的轻量检查项。
## 画图执行方式与图标保真（2026-12-04）

- 文章：[这个 skills 画架构图，图标终于是官方原版了](https://mp.weixin.qq.com/s/ss-aeaSKIdtzfUciFNkCrw)，YaboZhao / 硅基漫谈，页面发布时间 2026-11-13 21:29。读取状态：普通网页工具无法读取，随后用浏览器自动化取得标题、作者、时间及完整正文（含末尾 References）。未归档或提交原文、图片。
- 一手复核：[stack-diagram 仓库](https://github.com/caru-ini/stack-diagram)、[当前 SKILL.md](https://github.com/caru-ini/stack-diagram/blob/main/skills/stack-diagram/SKILL.md)。核对到内容/素材/布局/构建/视觉检查/交付分工，以及自包含 HTML 与派生格式、联网获取素材和可选公开图库步骤。未执行其脚本、安装或完成整个包供应链审查；本项目仅列条件候选，不宣称已集成或安全准入。
- 官方素材入口：[AWS Architecture Icons](https://aws.amazon.com/architecture/icons/)、[Google Cloud product icons](https://cloud.google.com/icons)、[Azure architecture icons](https://learn.microsoft.com/en-us/azure/architecture/icons/)。本轮核对官方资源入口与使用指引；具体图标、部署作用域和使用条款仍须按实际任务复核，不把第三方索引等同官方授权。
- 已有工具复核：本机可读 `archify` 入口标记版本 2.15，具备图型/schema、品牌资源、交付及视觉检查路径；`fireworks-tech-graph` 入口提供 SVG 与渲染导出路径。只用于校准调用协议的归属，不在运行规则缓存版本或命令，不代表本轮实际生成测试。
- 归位：`diagram-output.md` 按用途区分维护源与交付格式，补部署边界、品牌与普通图形的区别、同源导出、中文标签及渲染回读；产品侧只保留本领域载体选择，技术拓扑交回工程能力。具体方法是本项目转译，不是作者原话或模型效果证明。
- 未采纳：固定坐标/节点尺寸、第三方图库固定优先级、把所有架构图导向同一工具、自动双主题导出、图库分享推广，以及从通用模板推断真实公私网络。构建时下载不能自动消除商标或再分发限制。
- 复核条件：后端升级、图型或输出变化、图标来源失效、厂商素材更新或许可变化时重查一手资料；验证状态区分规则/fixture检查、实际消费试用与外部工具运行。

## 已参考的公开来源：AI 编码流程治理
### 微信公众号文章：GSD 工作流
- 来源：`https://mp.weixin.qq.com/s/VA_GhniSSrcJotXWlgk_lw`
- 标题：`让AI编程从"越写越烂"到"持续稳定输出"：GSD工作流-适合中大型项目的精准框架。`
- 公众号/作者：`暴走的xiao松鼠`
- 发布时间：2026-05-09 23:53:10 Asia/Shanghai
- 读取日期：2026-06-02
- 读取状态：已通过移动端微信 UA 公开 HTML 读取标题、作者/账号、发布时间、meta 描述和正文；本轮正文抽取仅用于结构化提炼，不归档文章全文到仓库。
- 许可证：未见明确复用许可证；本仓库只保留来源链接、读取状态、可迁移方法和吸收边界，不复制原文、图片、动图、命令说明、XML 示例或作者表达。
应用记录：`ai-assisted-engineering.md` 保留 OpenSpec / Superpowers / Harness / CAD Mode 路由；`ai-large-project-orchestration.md` 落成类 GSD 的大项目编排工作流，覆盖项目上下文账本、初始化流程、阶段拆分、原子任务包、Wave 依赖、GSD-CAD 双层协议、验证矩阵、暂停恢复和收口；`../../software-developer/references/workflow.md`、`scenario-routing.md`、`skill-tree.md`、`skill-tree-platform-leadership-ai.md`、`knowledge-graph.md`、`README.md` 和 `scripts/validate-trigger-paths.py` 同步治理入口与防漂移断言。
未吸收内容：
- 不复制 GSD 命令体系、文件模板、XML 示例、动图、截图、工具宣传语、作者口吻或完整外部流程。
- 不默认在项目中创建 `PROJECT.md`、`STATE.md`、`ROADMAP.md`、`CONTEXT.md` 等文件；状态载体优先复用项目已有 OpenSpec、ADR、任务计划、测试矩阵或本地文档。
- 不把“子 Agent + Wave 并行”写成默认开发方式；小修、一次性 demo、快速 MVP 验证和需求不清场景应先走轻量澄清、OpenSpec 或产品/系分补齐。
- 不把自动原子提交视为默认授权；Git 写操作仍遵循项目规则、工具权限和用户明确授权。
- 不把外部工具的命令、术语或自动化习惯凌驾于本仓库 `AGENTS.md`、项目本地规范、OpenSpec、Harness Plan、测试和安全边界之上。
### 微信公众号文章：Codex 官方团队：如何把 Codex 用到极致
- 来源：`https://mp.weixin.qq.com/s/6t8hu_XU48jC3T-fc_B5FQ`
- 标题：`Codex 官方团队：如何把 Codex 用到极致`
- 公众号：`产品设计频道BackChannel`
- 作者：`Daniel`
- 发布时间：2026-05-21 18:51:32 Asia/Shanghai
- 读取日期：2026-06-02
- 读取状态：已通过移动端微信 UA 公开 HTML 读取标题、公众号、作者、发布时间内嵌元数据和正文；本轮正文抽取仅用于结构化提炼，不归档文章全文到仓库。
- 许可证与官方性边界：未见明确复用许可证；该微信文章只作为公开文章来源，不作为 OpenAI 官方当前产品能力、模型、工具可用性或官方承诺依据；涉及 Codex 当前能力时必须核验 OpenAI 官方文档或当前会话工具状态。本仓库只保留来源链接、读取状态、可迁移方法和吸收边界，不复制原文、示例、提示语、目录结构、平台宣传语或作者表达。
应用记录：`ai-assisted-engineering.md` 新增 Codex 运行时协作模式，把 durable / pinned thread、voice / transcript、steering / queuing、thread automation / scheduled automation、goal、side panel / artifact 和 shared written context 转成工程协作入口；`ai-large-project-orchestration.md` 要求 automation、goal、artifact 和 written context 绑定 verifier、停止条件、状态位置、权限边界和人工确认点；`README.md` 和 `scripts/validate-trigger-paths.py` 记录来源边界与防漂移断言。
未吸收内容：
- 不把 Codex app 功能清单写成当前会话一定可用的工具能力，也不把该微信文章当作 OpenAI 官方当前能力、产品可用性、模型、工具或路线图承诺；涉及 Codex 当前能力时必须核验 OpenAI 官方文档或当前会话工具状态。
- 不默认创建 pinned thread、automation、goal、vault、外部 connector、长期 memory，不默认访问 Slack、Gmail、Calendar、浏览器登录态、桌面 GUI、外部 API、客户数据、生产配置或私有资料。
- 不把 voice/transcript、thread transcript、queue 或 automation 当作规格、授权、验证结果或 Git/部署许可；不复制文章示例、提示语、目录结构、作者表达、平台宣传语或未核验的未来能力。
### 微信公众号文章《想要团队提效？编程Agent必须统一，岗位必须融合，团队必须拆小！（很多人都不同意）》

- 58沈剑，公众号“架构师之路”，2026-11-24 发布，当日通过浏览器读取正文。[原文](https://mp.weixin.qq.com/s/G615cXgE-ox-ujtnv5mitA)
- 文中描述了编码加速后评审积压、分支冲突的现象。`evolutionary-architecture.md` 据此细化并行度的调整和复核方法。工具选型、团队编制及提效幅度仍取决于具体项目的证据。

### 微信公众号文章《AI时代，架构师的角色定位》

- 摩方笔记，公众号“剑桥摩方笔记”，发布于 2026-10-10。2026-11-23 通过浏览器读取全文。[原文](https://mp.weixin.qq.com/s/WnurupE4I4PGi0-DowrKJA)
- 参考文章对决策来由、样本代表性和开发投入的区分。历史取证归入 `adr-and-tradeoff.md`，AI 产品效果评审归入 `ai-assisted-engineering.md`。低频错误的专项抽样是本仓库对评审方法的细化。参考方案的适用条件和开发收益沿用既有规则。

### 微信公众号文章：放下代码：AI Native是通往架构师的快车道
- 来源/读取/应用：`https://mp.weixin.qq.com/s/fhEzrPbeez-_2bmJHqExCQ`；标题：`放下代码：AI Native是通往架构师的快车道`；公众号/作者：`大数据随笔`；发布时间：2026-05-23 12:00:00 Asia/Shanghai；读取日期：2026-06-02。已通过移动端微信 UA 公开 HTML 读取标题、作者、发布时间和正文；本轮未再执行 Playwright 等价浏览器取证，不归档文章全文。应用到 `ai-assisted-engineering.md` 的 AI Native 架构师工作面，覆盖 hardened 标准和 Agent 工作流设计；`ai-large-project-orchestration.md` 转成 OpenSpec、context ledger、GSD Stage/Wave/Atomic Task、验证矩阵和 CAD 候选缺口；`cad-mode.md`、`product-design.md`、`scenario-routing.md`、`README.md` 和 `scripts/validate-trigger-paths.py` 维护 Hardened Candidate 不能直接作为 Execution Grant 的边界。不把“放下代码”理解为放弃编码能力、代码审查、测试、验证或生产责任，不复制文章中的引用案例、岗位判断、作者表达、情绪化标题或传播性措辞。
- 不把 AI 生成 PR 数量、自动化轮数或外部团队案例写成工程质量结论，不把 Agent review / Agent test 替代高风险变更中的人工确认、架构审查、测试证据和生产门禁，不把岗位转型观点写成组织制度、绩效口径、裁员建议或团队角色结论。
### 微信公众号文章：置身钉内
- 来源/读取/应用：`https://mp.weixin.qq.com/s/_D20O0vpPXjSzjAKJmBYuA`；标题：`阿里内网万言离职书《置身钉内》原文，已刷屏`；公众号：`爬梯意外簿`；作者：`Corgi/滕雅辛`；发布时间：2026-06-05 16:21；读取日期：2026-06-07。普通 `curl` 返回微信验证页，随后使用 Codex in-app Browser 的 Playwright 接口读取标题、公众号、作者、发布时间和正文；页面声明内容由 AI 识图整理，仅作为公开转述/OCR 复盘材料。应用到 `ai-assisted-engineering.md` 的“AI 进入旧系统的架构门禁”，覆盖 context 架构、权限与权力边界、旧系统技术债、多端一致性、任务闭环、成本稳定性、可观测审计和演进切片；AI Native 流程和产品专家分别维护“AI 产品工程化准入卡”与“AI 产品发心、定位和用户张力门禁”。不复制原文、项目细节、组织评价、作者表达或标题传播话术；不把公开转述/OCR 内容写成钉钉、ONE 或阿里官方事实，不把单个企业协作产品复盘绝对化为所有 AI 产品或所有 SaaS 的通用结论。
### 微信公众号文章：从一份模糊需求，到一套可开发系统
- 来源/读取/应用：`https://mp.weixin.qq.com/s/HzbdrmNkT-OTRKdQh0c0Ug`；标题：`从一份模糊需求，到一套可开发系统：AI 全栈工作流的一次实战`；作者/账号：`KEEN的创享`；发布时间：2026-06-04 21:39；读取日期：2026-06-07。普通 `curl` / `web.open` 未取得正文或返回微信验证页，随后通过移动端微信 UA 公开 HTML 和 Codex in-app Browser 的 Playwright 接口读取标题、作者、发布时间和正文。应用到 `ai-assisted-engineering.md` 的“可开发系统工程化门禁”，要求从模糊需求、内容/多端原型或高保真 HTML 进入工程前，确认目标/非目标、前后台和多端边界、业务流、对象状态、规则权限、数据安全、接口候选、测试验收和发布路径；AI Native 流程和产品专家维护产品到工程秩序链路。不复制原文、案例项目、页面设计、提示词、技术选型、图片或作者表达；不把高保真原型、AI 生成页面或示例系统当成当前项目工程边界、OpenSpec、Harness Plan 或 Execution Grant。
### 微信公众号文章：架构30：架构思维：需求分析
- 来源/读取/应用：`https://mp.weixin.qq.com/s/B8Rap_MmAKmVN3f7eAnvCw`；标题：`架构30：架构思维：需求分析`；作者字段：`开心就好TF`；页面时间字段：2026-06-07 09:34:00 Asia/Shanghai；读取日期：2026-06-09。`web.open` 未取得正文，本轮未执行 Playwright 等价浏览器取证，随后通过移动端微信 UA `curl` 公开 HTML 读取标题、作者、发布时间和正文（发布时间取页面时间字段）；用于 `product-design.md` 的需求澄清门禁、`system-analysis-design.md` 的系分前需求分析门禁，以及 AI Native / 产品专家的需求分析结论卡；不复制原文、案例、作者表达、标题传播话术或时间投入比例，不把单篇文章观点写成组织制度、项目事实、执行授权或架构师必须越过产品 owner 的理由。
### 微信公众号文章：标准与需求基线
- 来源/读取/应用：`https://mp.weixin.qq.com/s/W44YHT-9bUCrSjsrZIYItw`；标题：`[013] 标准不是摆设——需求标准、设计标准、编码标准怎么写`。`https://mp.weixin.qq.com/s/MO8EsLHm9QNauNLDQ1Z05Q`；标题：`[014] 85%返工都是需求的锅——为啥说需求是软件的根本`。作者/账号字段为 `AIIIIlIIII`；页面时间字段分别为 2026-05-23 07:24:00 与 2026-05-26 06:21:00 Asia/Shanghai；读取日期：2026-06-09。首篇 `web.open` 未取得正文，随后两篇均通过移动端微信 UA `curl` 公开 HTML 读取标题、作者、发布时间和正文。应用到 `system-analysis-design.md` 的需求基线和高层/详细设计分工、`wind-coding-conventions/references/java-coding-conventions.md` 的规则原因/示例/验证方式与防御式编程、`../../software-developer/references/testing.md` 的需求驱动测试门禁，并由 `wise-agent` / 产品专家维护需求 / 设计 / 编码标准门禁。不复制原文、适航/DO-178C 语境、标题比例、案例、作者表达或标准条文；不把单篇文章写成通用合规结论、项目制度或 Execution Grant。
- 微信公众号文章《编写高质量代码注释与可读性重构指南》：`https://mp.weixin.qq.com/s/oDZRKB4rNlIrgbuP-qDbDA`。作者字段为 `techfightyang`，账号字段为 `秋之筠的技术哲思`，页面 `ct` 字段转换为 2026-06-13 21:14:40 Asia/Shanghai；2026-06-16 `web.open` 未取得正文，本轮未执行 Playwright 等价浏览器取证，随后通过移动端微信 UA `curl` 公开 HTML 读取标题、作者、发布时间和正文。公开内容用于参考 `wind-coding-conventions/references/java-coding-conventions.md` 的注释规约和 `../../software-developer/references/coding-review-deep-dive.md` 的注释与可读性重构 CR 门禁，要求先用命名、方法抽取、常量/枚举、强类型/值对象和测试表达意图，注释只补充业务约束、设计取舍、外部规则、历史坑点和 Why not；不得用注释掩盖弱命名、长方法、魔法值、弱类型、隐式契约或缺测试。不复制原文、代码示例、表格、排版、作者表达或标题传播话术；不把注释写成替代产品语义、架构设计、测试、源码阅读、CR 结论或验证证据的手段；不擅自删除承载历史决策、兼容说明、迁移参考或用户明确要求保留的注释。
### 微信公众号文章：需求分析和设计活动关键要点总结
- 来源/读取：`https://mp.weixin.qq.com/s/L5npvArj6EZhy20o-AsJ1Q`；标题：`需求分析和设计活动关键要点总结`；公众号：`软件需求分析和设计`；作者：`常识`；发布时间：2026-05-26 10:29:23；读取日期：2026-06-01。已通过移动端微信 UA 公开 HTML 读取标题、公众号、作者、发布时间和正文；随后使用本机 Chrome headless 作为 Playwright 等价浏览器读取到标题、作者、发布时间和正文；未见明确复用许可证。
- 应用记录：`system-analysis-design.md` 补充功能不是头脑风暴功能点，而是对象对外提供的可见、有价值交互行为、正向分解和逆向追溯，以及需求分析外部视角和设计内部视角；`skill-tree-architecture-design.md`、`README.md` 和 `scripts/validate-trigger-paths.py` 同步功能分配追溯、需求/设计分工与防漂移断言。
- 未吸收内容：不复制文章中的 GJB 章节表述、书籍推荐、课程机构推荐、作者自述或原文表达；不把军标/适航语境直接写成通用软件项目强制流程；不把“功能分配”绝对化为排斥用户反馈、业务探索或产品发现。
## ub-mode：模型约束与验证证据

- 来源：`https://github.com/unclebob/ub-mode/tree/57a8bdd28e45ed41900ace0bafa2ff76dd9ed70f`；2026-10-27 实际读取该版本完整 `README.md` 与 `SKILL.md`，核对文件树仅有这两份文档，未见 LICENSE。只用自有表述提炼通用方法，不复制原文、代码或安装该 Skill。
- 应用：`project-governance-service-api-modeling.md` 的“模型约束与校验责任”补充稳定约束与动态事实的责任区分；`../../software-developer/references/testing.md` 的“有限变异与验证结果判读”补充有界检查和证据分类。最小修改、根因修复、行为测试、重构保行为及减少共享状态已有覆盖，复用既有规则，不建立新模式。
- 对照：2026-10-27 实际读取 `https://pitest.org/quickstart/basic_concepts/`，核对等价变异及 Killed、Survived、No coverage、Non viable、Timed Out、Memory error、Run error 的区分；借鉴判读方法，不要求消费项目采用 PIT。
- 工具边界：同日实际读取 `https://github.com/unclebob/crapper`、`https://github.com/unclebob/dryer`、`https://github.com/unclebob/mutator` 的 README。说明文档中存在自动安装依赖、采集失败按零覆盖处理、无法编译计为变异已杀死等行为；本轮未运行或完成这些工具的源码安全审计，不视为可直接接入。未来评估须固定版本，核对项目工具链、副作用、输入报告与结果语义。
- 不吸收：固定 CRAP / 相似度阈值、强制纯函数或单写者、每个动作记录日志、自动清理工作树及提交推送。既有能力足够时不添加工具或规则；类型保证不替代动态权限与一致性检查，扫描命中不替代业务判断，结构校验与小样本试验不证明稳定编码能力提升。

## OpenCode：生成产物的维护边界

- 来源：`https://github.com/anomalyco/opencode/blob/b431db8de0eb93af86ecbddb7bdf4c1bd402d3e3/AGENTS.md`。2026-10-28 实际读取当前正文，并固定版本回读生成客户端、General Principles、Complex Logic 与测试条款；截图只作线索。固定版本抓取曾因沙箱 DNS 失败，经网络授权重试成功。
- 应用：原文的客户端源定义修改后再生成要求，转化到 `../../software-developer/references/workflow.md` 的“生成产物与脚手架”，由 `../../software-developer/references/coding-review-deep-dive.md` 引用；`project-agents-template.md` 在可裁剪正文中补足防御依据、信任边界、函数抽取、注释、真实测试与生成关系。内部静态契约、一次性脚手架与人工改动保护结合本项目既有约规限定，不声称原文已给出全部通用分类。案例复用既有公共契约与项目模板题集。
- 边界：只用自有表述记录方法和来源，不复制正文、示例或引入工具。重复校验、函数抽取、真实行为测试与范围控制复用已有规则；不迁移 Bun、Effect、分支命名、三目偏好、固定审批或测试命令，不把作者对模型的评价当作能力证据。

## AI Engineer CODE 2026：AI 编码的反馈与验收

- 一手来源为 Lauren Tan 的 [All Code Is Slop (Except Mine)](https://ai.engineer/code/2026/talks/lauren-tan)。2026-11-23 已读大会讲稿与分章说明，重点核对 Dune 的模块边界、定时器变通被仿照和运行中验证功能三例。同日已读秋哥的[中文解读](https://mp.weixin.qq.com/s/SIwgzgl6nP_RobdJaGxV7A)，用作定位演讲的线索。
- 应用在 `../../software-developer/references/workflow.md` 的“代码修改前”和“代码修改后（必须验证）”。消费项目决定适用的接口、驱动和检查。文中团队的框架禁用项、PR 数和撤销率仅属原案例。这里仅提炼方法，未转载讲稿、配图或代码。
- 2026-11-23 核对 [OpenAI 的工程实践](https://openai.com/index/harness-engineering/)中用结构检查约束依赖并给出可操作诊断的做法，以及 [Anthropic 的 Agent 评测方法](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)对环境终态与执行轨迹的区分。[GitHub 对编码 Agent 的使用建议](https://docs.github.com/en/copilot/responsible-use/agents)强调限定任务和独立核实结果。据此在合成 Java 消费案例中单独验证用户入口，以错例与合法实现校准检查器。仅转述方法，实际合并策略由各宿主决定。

## IDE 辅助编码与运行证据

编码执行与IDE方法已迁移到 `../../software-developer/references/ide-assisted-coding.md`，本轮来源记录由 `../../software-developer/references/source-map.md` 维护；不复制运行方法。

## 提炼边界

- 2026-11-23 回读 Parnas 的[模块分解论文](https://www.cs.lafayette.edu/~gexia/cs301/resources/parnas.html)中 KWIC 的变更比较与结论，以及 SEI [ATAM 实践报告第三节](https://www.sei.cmu.edu/documents/2021/2003_004_001_14150.pdf)的场景优先级、敏感点和权衡点。前者支持沿用按变化原因分配职责的现有规则；后者用于完善 `adr-and-tradeoff.md` 中约束改变后的方案复验。《荀子·正名》的[同异与名实讨论](https://zh.wikisource.org/wiki/荀子/正名篇)用于反问同一术语实际承诺什么结果。此处是现代评审类比，工程结论以业务入口和测量为据。仅转述方法。

- 2026-11-23 通过浏览器实读 leo令国（Leo聊系统思维）2026-10-19 发布的[《架构师必须具备的8 个底层能力》](https://mp.weixin.qq.com/s/nO4K1Fkx35HpY4UuaqTrpQ)。采用“抽象”一节对省略属性的追问，以及架构视图只覆盖特定问题的提醒。在 `project-governance-service-api-modeling.md` 的“业务语义与软件结构”中将其转成成对场景检验。聚焦、信息隐藏、契约、约束取舍与演进沿用现有规则。文中的改动处数与指标数量只作举例；本次引用限于来源与方法归纳。
- 2026-11-30 通过浏览器重新读取上篇全文，并读取同作者2026-10-24发布的[《系统工程师必须掌握的架构概念关系图》](https://mp.weixin.qq.com/s/75n3tdBlDnGZnsLjCMzX8Q)全文；后者常规抓取失败，浏览器取得标题、作者、时间和完整正文。两篇是同一作者的连续论述，不作两份独立效果证据。
- 本轮结合现有提供者职责与验证方法，重构契约、约束、取舍和演进的判断联系：契约围绕消费者行动及可兑现保证；取舍检查结构调整与代价转移；约束区分当前边界、可改变条件与假设；演进区分候选、既有依赖和在途承诺。细节分别归 `project-governance-service-api-modeling.md`、`architecture.md`、`adr-and-tradeoff.md`、`evolutionary-architecture.md`，多视图的合法投影与真实冲突归 `diagram-output.md`。这些是本项目的方法转译，不冒充作者原文或已经证明的行为收益。
- 同日核对 [ISO/IEC/IEEE 42010:2022 官方公开说明](https://www.iso.org/standard/74393.html)：标准区分架构与架构描述，规范描述中的概念关系，不规定创建描述的流程、方法、工具或格式。未读取付费标准全文，不声称逐条符合性。回读上列 Parnas 论文的信息隐藏与变更比较，用于校准“按变化频率划模块”的简化表述。未采纳固定视图/框架数量、修改处数评分、全员一致方可裁决或架构与实现验证脱离的要求；不复制原图与正文，不引入外部工具。
- 代码评审类来源适合沉淀为 Review 判断顺序、评论分级、协作礼仪、变更颗粒度和提交说明质量。
- 不复制文章正文、付费内容、仓库示例、站点图像、品牌表达、组织内部流程或外部脚本。
- 不声称技能代表外部作者、组织或云厂商观点。
- 对当前不可复核、已删除或只剩索引页的文章，不得继续作为已吸收来源；相关能力只能按通用工程方法、项目事实或其他可核验来源表达，并标明待核验。
- 生产、资金、安全、合规、外部 API、SDK、云产品或法规规则，不能从通用 Review 指南推导结论，必须回到对应官方来源和项目事实。
- 外部 API、SDK、云产品、开源组件、法规标准和安全基线具有时效性。引用这类来源时，必须按最新官方来源、项目 lockfile、本地依赖树、合同或专业确认结果复核，并记录核验日期。
- 不把外部文章中的传统文化、医学类比、个人修习语境或作者价值判断写成工程结论；只可吸收问题核心诊断、变化治理、反脑补证据边界和产品/架构协作门禁。
- 与现有 Skill 规则重复时，只升级一个权威位置；其他文件只做摘要和链接，避免规则漂移。

### HTTP API 与 RESTful 语义（2026-09-21）

- MDN HTTP request methods：`https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods`。实际读取。吸收 `GET` / `POST` / `PUT` / `PATCH` / `DELETE` 的方法语义，以及 safe / idempotent 分类；不把 MDN 示例路径当项目 API。
- MDN Idempotent：`https://developer.mozilla.org/en-US/docs/Glossary/Idempotent`。实际读取。吸收重复请求的意图效果与服务端保证边界；不把方法名本身当幂等证据。
- RFC 9110 §9.3.3、§17.9：`https://www.rfc-editor.org/rfc/rfc9110.html`。2026-09-21 实读 POST 的资源处理语义和 URI 敏感信息风险；有依据的 POST 查询可作为正式契约，不强制迁移到 GET，也不把请求体本身当保密措施。复杂查询的长度限制须由项目事实另证。
- 归位到 `project-governance-service-api-modeling.md` 的“HTTP API / RESTful 契约裁决”：资源、方法、状态码、查询参数、幂等、并发、兼容和业务数据 / 派生交付 / 原型责任边界。HTTP 规范只作技术基线，具体路径仍由项目消费者和兼容事实决定。
