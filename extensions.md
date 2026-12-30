# 演进扩展轴（bootstrap 之后）

规范架构、规范选型、规范约束工程是每个项目的基础交付，不属于可选扩展。下列能力是在基础约束包之上，已由 **erp-go-vue-pg / 样板 ERP** 证明有价值的专题细化。

## 已细化进 skill 正文（选型即读）

| 主题 | skill 文件 | 升格时机 |
|---|---|---|
| 若依架构本质（身份 · 权限 · 安全 · 系统管理） | [ruoyi-essence.md](ruoyi-essence.md) | 多人企业后台选型、出图、用户权限或安全加固；借本质不抄皮 |
| 流程族 + 唯一进度事实 | [flow-family.md](flow-family.md) | 第二条跨模块链或长进度条 |
| 模块金样 PRD | [module-gold.md](module-gold.md) | 第二域复用范式 / 数据范围 |
| 公式 + 数据库双事实源 | [dual-source-docs.md](dual-source-docs.md) | ERP/账本类立项即建骨架 |
| 数据保护与落表（ID/模式/删除作废…） | [data-protection.md](data-protection.md) | 有持久化即读；类别可扩展 |
| 测试与验收（唯一口径/开跑/主题/视口断点/步骤断点续测/预填/整包编译） | [test-acceptance.md](test-acceptance.md) | 有 UI 闭环即读；**全文进测试 AGENT**，禁阉割成摘要 |
| 约束成熟度反证全集 | [constraint-baseline.md](constraint-baseline.md) | 绿场宣称完成前；逆向补齐时 |
| 前端工程横切（分页/异步竞态/队列/鉴权态/防抖防重/缓存） | [frontend-engineering.md](frontend-engineering.md) | 有独立前端即读；类别可扩展 |
| 后端工程横切（并发锁/负载资源/性能高效/对抗审查） | [backend-engineering.md](backend-engineering.md) | 有独立后端即读；类别可扩展 |
| 全局样式基底 + 已定案 UI 闸 | [frontend-ui.md](frontend-ui.md)、`check-agreed-ui-defaults.py` | 有前端即写入；开局即用；日常写页只认本条 |
| 选择器/可滚清单表头固定 | [frontend-ui.md](frontend-ui.md)、`check-picker-header-pin.py` | 有表格选择器或可滚清单即写入；新页用登记壳自动遵守 |
| DESIGN.md 视觉语种种子（awesome-design-md） | [design-md-seed.md](design-md-seed.md)；模板 `templates/前端风格调研.md` + `templates/style-options-board.html` | 无 VI·要气质 **或** 重构前端视觉：调研→HTML 选项板→择定；Stage 0，不与 taste/ui-ux-pro-max 抢生成 |
| 外部 UI skill 路由（防与 frontend-ui / 种子打架） | [ui-skill-router.md](ui-skill-router.md)、`companion/ui-skill-router/` | 仅落地页/外部设计系统/正式评审/无障碍专项；不替代壳令牌；服从已有 DESIGN.md |
| 定稿锁（询问入锁 + 硬闸） | `admin/sealed/`、`check-sealed-locks.py`；继承准则 §3.23；研发流程 | 绿场即写入空 registry；功能完善后询问入锁 |
| 通用踩坑 + 约束结晶 | [pitfalls.md](pitfalls.md)、[constraint-crystallization.md](constraint-crystallization.md) | 绿场即建 QA 手册；第 2 次同类坑升格 |
| 项目内流程全文（禁外挂 skill） | [templates/AGENTS.flow.md](templates/AGENTS.flow.md) | 有长链即写入 `agent/AGENTS-流程.md` |
| 主屏幕 Web Push（苹果 / PWA） | [web-push-pwa.md](web-push-pwa.md) | 要做系统通知栏推送或事件总线加苹果通道 |
| 手机端 PDF 下载（Chrome Headless） | [mobile-print-pdf.md](mobile-print-pdf.md) | 手机/微信要下载或转发 PDF；或生产中文方框、部署因装浏览器卡住；或改打印分页/行高/表内图高 |
| 钉钉企业内部应用（免登 / 工作通知） | [dingtalk-corp-app.md](dingtalk-corp-app.md) | 钉钉工作台免登或工作通知；跨项目移植四键与 userid 映射 |
| 数据容灾与备份（双轨 · 密钥成对） | [data-disaster-recovery.md](data-disaster-recovery.md) | 有生产持久化库；清空/异地镜像/成对恢复 |
| 对象存储读图缓存（稳定地址 · 本机缓存 · 缩略图） | [object-store-media-cache.md](object-store-media-cache.md) | 私有对象存储 + 页面反复读图；或 OSS 流量账单、签名地址抖动、打印 HTML 上桶 |
| 动生产库修复纪律（备份·本地还原·Excel） | [prod-data-repair.md](prod-data-repair.md) | 凡写生产库修数/改号/清洗；与排障「答部署」分轨 |
| 打包部署运维（深合并 · 静默切换 · 节点隔离 · 上传进度） | [deploy-ops.md](deploy-ops.md) | 有一键部署；部署节点选择、管理与首次配置；上传进度可见；升级保 config、短切、失败回滚 |
| 默认伴生 skills（马尾辫 · Grill · 前端） | [companion-skills.md](companion-skills.md) | 装 arch 后必检；真实场景可触发 |

## 仍属「长大再升格」（仅索引）

| 扩展 | 何时升格 | 样板 ERP 入口 |
|---|---|---|
| 能力装配（开闭已登记环） | 一客一流程/交互差异 | 能力装配 PRD；skill 金样 [capability-assembly.md](capability-assembly.md)（三分 Tab） |
| 模块流程图（讲解图≠进度） | 要对业务讲清链 | 模块流程图 PRD + moduleflow |
| 新手引导 Tour 同步 | 有引导且改入口 | 新手引导 PRD + check-guides |
| 列表字段配置（跟账号） | 多角色抱怨列 | 列表字段配置 PRD |
| 全局搜索硬约束 | 有顶栏搜索 | 前端 AGENT + 后端命中序 |
| QA 手册（复盘库） | **已升格为绿场必备骨架**；第二次踩坑继续追加并结晶 | `docs/QA手册/README.md` |
| PRD 文档标准分档 | 多份 PRD 质量漂移 | `docs/文档模板/PRD文档标准要求.md` |
| 数据补齐 / 迁入舱 | 要承接旧账 | 数据补齐 PRD |
| search_path / 非超户运行账号 | PG 多 schema 上线 | 数据 AGENT |
| 业务日 vs 落库日 | 有过账与报表 | 数据 AGENT |
| 结存过账唯一入口 stockpost | 有库存账 | 后端 AGENT + 公式 INV-* |
| 列表状态筛禁草稿 / 默认藏取消作废 | 有单据列表 | 前后端 AGENT |

## 使用规则

1. 绿场：根 AGENTS 对「仍属长大」只留索引行；对「已细化」按升格时机写入摘要 + 指针。
2. 逆向样板 ERP：核对流族/金样/双说明书是否齐；缺架构图套装则补。
3. 禁止 skill 与项目 AGENTS 长期双源抄同一长文——项目落摘要，细节可外链 skill 或项目专节一处。

| 活文档随开发完善 | [living-docs.md](living-docs.md) | 出图后、改表/改链/改壳、完成审查 |
