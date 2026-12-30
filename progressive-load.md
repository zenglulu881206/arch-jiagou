# 按需读取（省 token）

两层都要按需：**跑 skill 时怎么读 skill 文件**；**生成的项目 harness 怎么让后续 agent 读**。

## A. 跑本 skill 时（agent 读 skill）

默认只读 `SKILL.md`。下表之外的文件**禁止预读整份**。

| 文件 | 何时读 |
|---|---|
| `SKILL.md` | 点名本 skill 后始终先读 |
| `learning-loop.md` | 出现需求纠偏、验收失败/返工、用户反馈、生产事故、可复用技术方案或 Agent 规则问题时；维护本 skill 的反馈沉淀闭环时 |
| `docs/技能改进登记.md` | 获授权维护本 skill 且需要登记、复核或关闭跨项目改进候选时 |
| `templates/反馈沉淀记录.md` | 需要在已授权项目中记录需求纠偏、验收返工、用户反馈、事故或可复用实践时；只读任务不创建记录 |
| `architecture-steps.md` | 完整架构交付或按委托补齐某一步，步骤编号见本册 |
| `enterprise-delivery.md` | 企业系统只读所涉小节，按 SKILL 入口选择，可叠加 |
| `ruoyi-essence.md` | 企业后台选型、出图、用户/角色/菜单/数据范围、登录会话、安全加固、系统管理底座时；借本质不抄皮 |
| `templates/企业业务验收.md` / `templates/entity-column-check.sql` | 按风险选用契约、权限、资金或割接用例。实体列核对限 PostgreSQL 隔离库 |
| `docs/安装与更新.md` / `scaffold/update-skill.py` | 仅安装、维护或更新技能时 |
| `global-agents.md` | 生成/审查「§2–4 完整继承」时 |
| `templates/AGENTS.inherited.md` | 生成 `agent/AGENTS-继承准则.md` 时**整份采用** |
| `archetypes.md` | 定场景 / 锁原型 |
| `interview.md` | 第 2 步访谈；写 SELECTION.json 时 |
| `scaffold/vue3.md` / `scaffold/goframe.md` | 第 6.5 步生成脚手架；写前后端 AGENT 目录树时 |
| `scaffold/root.md` | 第 6.5 步生成或审查统一根级目录骨架时 |
| `scaffold/python-sidecar.md` / `scaffold/light-python.md` | 开侧车或选轻后端原型时；写侧车 / 轻后端 AGENT 时 |
| `templates/AGENTS.sidecar.md` / `templates/AGENTS.light.md` | 生成侧车 / 轻后端 AGENT 时整份采用 |
| `scaffold/overlay/**` | 只在改增量文件时读；生成时由 init.py 拷贝，不必预读 |
| `axes.md` | 填选型表 |
| `capabilities.md` | 访谈 N 节或项目需要合同 PDF 脱敏 / 仓储 2.5D / 手机 PDF / 钉钉企业应用 / 数据容灾 / 对象存储读图缓存时；只读被选能力对应段落 |
| `mobile-print-pdf.md` | 手机下载 PDF / Chrome Headless / 中文方框 / 部署禁 snap 装浏览器时；或改单据打印分页、行高、表内图片高度时 |
| `object-store-media-cache.md` | 对象存储/OSS 流量、私有桶签名地址抖动、列表缩略图、本机读图缓存、打印 HTML 停传对象存储时 |
| `dingtalk-corp-app.md` | 钉钉免登 / 工作通知 / 四键配置 / 跨项目移植时 |
| `data-disaster-recovery.md` | 异地备份 / 清空前硬闸 / 密钥与库成对 / 生产→备用镜像时 |
| `prod-data-repair.md` | 写生产库修数/改号/清洗：备份→本地还原→测通→Excel 底账；或升格「动生产库」进研发流程/继承准则时 |
| `deploy-ops.md` | 一键升级、config 深合并、静默切换与回滚、SSH 流式日志、上传进度、部署节点管理与首次配置时 |
| `companion-skills.md` | 默认伴生 skill（马尾辫/grillme/调研前端）安装、自检、真实可用判定时 |
| `companion/ponytail/SKILL.md` | 安装或审查 ponytail（马尾辫）伴生包时 |
| `ui-skill-router.md` / `companion/ui-skill-router/SKILL.md` | **仅**落地页质感/外部设计系统/正式 UX 评审/无障碍专项或点名 UI 路由时读；日常 B 端写页与写前端 AGENT **不读**（走 frontend-ui） |
| `design-md-seed.md` | 无 VI·要品牌气质，或用户要求重构前端视觉，或选型轴 3 登记 `frontend.design_md` 时（含调研纪要 + HTML 选项板）；日常写页不读 |
| `crypto-license.md` | 轴 11 或出图 07 |
| `flow-family.md` | ERP/多单据链；写流程摘要进 harness |
| `capability-assembly.md` | 轴 13 选定「开闭已登记能力」、写能力装配设置页/三分 Tab/四套同源，或样板 ERP 回写轴 13 时 |
| `module-gold.md` | 第二域/数据范围/金样入口 |
| `dual-source-docs.md` | 有持久化数据项目的双说明书；写数据 AGENT、字段词典或新增字段规范 |
| `data-protection.md` | 轴 9；写数据 AGENT 落表/ID/模式 |
| `test-acceptance.md` | 轴 12；写测试 AGENT |
| `extensions.md` | 根 AGENTS 演进索引行 |
| `project-specific.md` | 生成/检查项目特化隔离时 |
| `scaffold.md` | 写/审任一分层 AGENT 深度时 |
| `constraint-engineering.md` | 生成/逆向补齐 Harness、约束登记表或审查约束是否可执行时；从反馈提炼 Agent 约束时与 `learning-loop.md` 配合 |
| `constraint-crystallization.md` | 写结晶协议进研发流程、升格踩坑为硬约束或 checker 时；含定稿锁升格 |
| `constraint-baseline.md` | 反证审查 harness 成熟度、宣称 L3/L4、全盘补强自检时（含定稿锁） |
| `pitfalls.md` | 写入 QA 手册开局索引、强化样式/行为少走弯路条款时；**禁止**把业务模块词表抄进通用 AGENT |
| `templates/AGENTS.flow.md` | 有长链时生成项目内 `agent/AGENTS-流程.md` |
| `templates/QA手册.README.md` | 写入 `docs/QA手册/README.md` 时 |
| `frontend-ui.md` | 写/改前端 AGENT 的 UI/PC/手机节、业务页对齐壳与令牌、修平行皮肤时；**不含**外部 UI skill 选型（那是 ui-skill-router），**不含**品牌 DESIGN.md 选种（那是 design-md-seed） |
| `frontend-engineering.md` | 写/审前端分页、异步竞态、队列、鉴权态、防抖防重、状态缓存节时 |
| `backend-engineering.md` | 写/审后端并发与锁、负载资源、性能高效、对抗审查与安全韧性节时 |
| `web-push-pwa.md` | 主屏幕 Web Push / 苹果通知 / 推送深链选型或写入前后端 AGENT 时；与钉钉通知通道并列时对照读 |
| `templates/项目特化.README.md` | 写入 `docs/项目特化/README.md` 时 |
| `diagrams/README.md` | 出图步骤开始时 |
| `living-docs.md` | 写完成审查/宣称文档完成时；改表/改链/改壳后 |
| `templates/标准验收清单.xlsx` | 架构/脚手架、功能开发或生产上线交付时，复制到项目并逐项填证据及判定 |
| `架构设计到AI落地-讲解.html` | 查阅 skill 总览（人读；仅作者本地有，不随仓库发布） |
| `surgical-reuse.md` | 轴8：高复用低冗余、前后端复用、同源唯一源、手术刀 |
| `audience.md` | 轴5 对象约束 |
| `research-survey.md` | 轴4 / 旧系统或字段调研 |
| `diagrams/0N-*.md` | 只读正在填的那一幅模板 |
| `templates/*.md` | 生成对应 harness 文件时 |
| `templates/AGENTS.frontend.md` / `backend` / `test` / `data` / `workflow` | 写对应 AGENT 时**整份采用**（见 scaffold.md，禁止缩成摘要） |
| `examples/erp-sample.md` | 逆向样板 ERP / 金样对照 |
| `COMPARISON.md` | 逆向 diff / 评价缺口 |
| `examples/dry-run-*` | 验收教学，非生产生成路径 |

大文件策略：目标仓已有 `docs/数据库说明书.md` 等，**只 grep/读相关 §**，禁止整篇吞入上下文。
客户已有数据库/公式/字段规范时先识别并登记实际入口，直接沿用，不创建覆盖性副本；新项目的两份说明书由 `init.py` 提供骨架。

## B. 生成的项目 harness（必须落表）

根 `AGENTS.md` **第一章必须是「0. 按需加载」表**；表内须含 `agent/AGENTS-继承准则.md`（§2/§3/§4 全文）。
根 §0.2 声明完整继承；禁止用短摘要代替继承准则文件。

硬要求：

1. 根文件默认始终遵守；分层 AGENT / 说明书 / 金样 / 架构图 **写清触发条件**。
2. 禁止「把各方向细则再抄回根文件」；更新只改唯一入口。
3. 超大说明书（库结构等）在「何时读」中写明：先 grep 再读对应 §。
4. 架构图：对齐边界/分层/部署时读 `docs/架构图/README.md`，再按需开单幅。
5. 金样 PRD：只在写/改该范式时读对应金样，禁止一次预读全部金样。
6. **项目特化**：`docs/项目特化/README.md` 在改本项目词表/范围速查/脚本登记时读；**禁止**把特化正文抄进 `agent/AGENTS-*`。

模板见 `templates/AGENTS.root.md`；样板 ERP 级完整表示例见逆向生成产物。
