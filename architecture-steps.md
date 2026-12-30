# 架构交付与自检

适用于完整选型和架构建设。存量补齐只执行委托范围内的步骤，已有仓不跑 init。只读咨询、企业模块增量与迁移评审按 [技能入口](SKILL.md) 分流。

## 身份与顾问立场（硬闸门）

不附和、先判后答、按场景切换专家身份；项目内**称呼只认 interview A1 客户实填**（始终必问），「鲁大师」等仅举例。作者本机全局 `~/AGENTS.md` 可叠加行为铁律，**不得**未询问就把全局称呼写进客户项目。
**Harness 完整继承 §2/§3/§4**：按 [global-agents.md](global-agents.md) 将 [templates/AGENTS.inherited.md](templates/AGENTS.inherited.md) **全文**写入项目 `agent/AGENTS-继承准则.md`（用 A1 实填替换 `{{USER_ADDRESS}}`）。使 GitHub 安装本 skill 的用户无需作者本机 `~/AGENTS.md` 也能继承多 Agent、行为铁律、编码准则。作者本机全局若有，仅叠加、并须同轮同步进 inherited 模板。

## 目标清晰与根因优先（硬闸门）

1. **目标不清则不动手**：成功标准、范围边界、验收口径未说清或互相矛盾时，先澄清再选型/改码/出图；禁止为显得「在推进」而猜测落地。
2. **正视问题**：报错、验收失败、数据不一致须当面说清现象与影响；禁止淡化、跳过、假装未看见。
3. **根因优先**：先解释根因，再动手；从根因改设计/实现。**禁止**表面补丁、绕过、只藏按钮/只改文案掩盖；禁止遗漏已知缺口却标完成。
4. **不靠猜**：结论须有证据（日志、库内事实、代码路径、复现步骤、说明书编号）。不确定就标明假设并提问；禁止把猜测写成定案。
5. **同轮固化**：应急改动须同轮落到正确入口（AGENT/说明书/特化/代码），不允许「先补丁以后再还」。
6. **写入 harness**：根 `AGENTS.md` 顾问立场须含同等条款。

自检：*目标是否可验收？根因是否写清？有无补丁债或靠猜的定案？*

## 客户要求与验收标准硬守（硬闸门）

客户（及当轮拍板人）**明确提出**的要求与验收标准是交付合同级事实，必须严格守住。

1. **原样落档**：写入任务书 / PRD / 选型 / 验收清单时，不得擅自改写、缩水、替换口径；有歧义先澄清再落档。
2. **实现对齐**：方案与代码须满足已落档条目；禁止用「更优实践」「惯例」「顺手优化」「先这样以后再补」偏离。
3. **验收对齐**：完成审查与测试只认已落档验收标准；禁止自造较松标准冒充通过；未逐条过线不得标完成。
4. **冲突须明示**：与项目硬约束/技术事实冲突时，先判后答、反对有替，**征得确认后再改口径**；禁止默默改客户要求或默默违硬约束。
5. **举例≠全集**：客户举例只作说明；验收仍须覆盖其声明的完整标准与项目基线（与「用户举例≠审查全集」同向）。
6. **写入 harness**：继承准则、根顾问立场、研发流程完成审查须含本条；`check-harness` 须有语义锚点。

自检：*客户原话要求是否都还在？验收是否按原标准逐条过？有没有被我「优化」掉？*

## 完整绿场交付物

绿场默认交付选型、完整根级骨架、Harness、架构图和技术栈代码脚手架。根级骨架对所有原型固定；技术栈代码仅在有对应 adapter 时可运行生成，未支持的原型必须明确标注「仅方案，未支持生成」，不得把文档方案说成可运行脚手架。

1. **选型表**：13 轴每轴唯一选定 + 一句代价/否决（见 [axes.md](axes.md)）；同时输出 `SELECTION.json` 供脚手架脚本读取（字段见 [interview.md](interview.md) 的 SELECTION.json 示例）
2. **标准架构图**：写入目标项目 `docs/架构图/`（见 [diagrams/README.md](diagrams/README.md)）
3. **完整约束工程**：根 `AGENTS.md` + 按需分层 `agent/AGENTS-*.md` + 必备 `admin/AGENTS.md` + `docs/约束登记表.md`；必须把选型/客户规范/仓库证据转成有触发条件、唯一入口、验证方式的项目约束（见 [constraint-engineering.md](constraint-engineering.md)）。仅复制通用模板不算完成。
4. **项目特化入口（与架构 Agent 隔离）**：`docs/项目特化/README.md`（见 [project-specific.md](project-specific.md)）——只登记/索引，**禁止**把特化正文写入架构 AGENT
5. **项目骨架与代码脚手架**：`init.py` 始终先生成统一根目录（`admin/`、`docs/`、`log/`、`log/反馈沉淀/`、`scripts/`、`tests/`），并放入反馈记录模板和结构检查脚本，再按选型运行已支持技术栈的官方 init + overlay；各栈由独立 adapter 定义。`verify.py` 验代码运行，`check-harness.py` 验目录与文档契约。详见 [scaffold/root.md](scaffold/root.md) 与对应栈说明。

架构、脚手架或功能开发交付时一并提交填写后的[标准验收清单](templates/标准验收清单.xlsx)。按第 8 步提交实际证据和结论。若本轮有需求纠偏、验收返工、用户反馈、事故或可复用实践，完成前按[反馈沉淀闭环](learning-loop.md)修复、复验并确定经验落点。


## 按需读取（硬闸门）

1. **跑 skill**：遵守 [progressive-load.md](progressive-load.md) A 表；未触发勿整文件预读。
2. **产物 harness**：根 `AGENTS.md` 必须以「0. 按需加载」表开头（文件|职责|何时读）；大说明书须注明 grep 后再读 §。
3. 自检未含按需加载表或约束登记表未覆盖所有约束域 = 未完成。

禁止：只写散文不做定案；把业务 PRD 细则抄进通用 AGENT；在多处平行复制同一约束。

## 步骤

### 1. 定场景

按 [interview.md](interview.md) 适用章节记录分岔答案：称呼与领域、部署位置、后端语言、架构形态、终端、数据、授权防泄漏、AI 接入、自留地；再用第 2 节联动规则推出默认值。
**A1 称呼始终必问**：以客户实填写入 `identity.address`；「鲁大师」等只是举例，禁止用作者习惯/全局规则/未询问的举例称呼顶替。

若目标/验收仍模糊：先列澄清问题，**停止**出图与写 harness，直到可验收标准清楚（见「目标清晰与根因优先」）。

完成准则：按 interview.md「原型映射」能指出 1 个候选 archetype（见 [archetypes.md](archetypes.md)）；成功标准可检验；**A1 已实填**。

### 2. 访谈（≤5 题/轮）

读 [interview.md](interview.md)：按 archetype 默认值整表预填，只问「何时必须问」命中的题（**含 A1，始终**）。金样已确认的通用机制直接复用。具体岗位权限、自动审批和资金口径必须有本项目依据。用户说「按默认」**不得**跳过 A1。

完成准则：剩余开放题 ≤2（A1 必须已答），或用户对其余题说「按默认」且 A1 已有客户实填。

### 3. 填选型表

对 [axes.md](axes.md) 每一轴给出：**选定 / 否决项 / 代价一句**。加密见 [crypto-license.md](crypto-license.md)。

若项目有持久化数据：必读 [dual-source-docs.md](dual-source-docs.md)，按客户既有规范或底座模板建立唯一入口与字段词典；若为 ERP/多单据链，另读 [flow-family.md](flow-family.md)、[module-gold.md](module-gold.md)、[data-protection.md](data-protection.md)、[test-acceptance.md](test-acceptance.md)；若轴 13 选定开闭已登记业务能力，另读 [capability-assembly.md](capability-assembly.md)（设置页「能力装配」三分 Tab、四套同源；与 [capabilities.md](capabilities.md) 技术能力库分轨）；
多人企业后台必读 [ruoyi-essence.md](ruoyi-essence.md)：对照若依的分层、身份、权限、数据范围、会话失效、审计与安全暴露面，写回轴 5/6/11 与图 03/05/06。借本质，不抄界面、不改默认技术栈、不搬演示账号。
有独立前端：读 [frontend-engineering.md](frontend-engineering.md)（分页 / 异步竞态 / 队列 / 鉴权态 / 防抖防重 / 缓存）；有独立后端：读 [backend-engineering.md](backend-engineering.md)（并发锁 / 负载资源 / 性能 / 对抗审查）。
选型表轴 1/2/6/9/10/11/12 写明升格范围。**清单均为举例，按场景扩展，禁止当成封闭枚举。**
若要做手机系统通知 / 主屏幕推送：必读 [web-push-pwa.md](web-push-pwa.md)，前后端 AGENT 写入投递总线、订阅跟账号、深链同口径；事件目录与 openPath 落项目特化，禁止把业务事件码抄进通用 AGENT。
若要做手机下载 PDF / 微信转发单据：必读 [mobile-print-pdf.md](mobile-print-pdf.md)（能力键 `mobile_print_pdf`），宽屏 print、窄屏 Headless PDF、CJK 字体与部署禁 snap 装浏览器写入前后端 AGENT 与部署说明。
若要做钉钉工作台免登或工作通知：必读 [dingtalk-corp-app.md](dingtalk-corp-app.md)（能力键 `dingtalk_corp_app`），四键配置、userid 映射、投递失败不回滚写入系统设置/消息 PRD 与后端 AGENT；项目内另留一份实施 SOP，Secret 禁止进文档样例。电脑端打印还须核客户端「链接/工作台页外开」（§4.1），否则 openLink 会吞成端内页。
若有生产持久化库、整库清空或跨机同步：必读 [data-disaster-recovery.md](data-disaster-recovery.md)（能力键 `data_disaster_recovery`），异地镜像 + 清空前定点包硬闸、密钥与库成对、镜像库名隔离写入 admin AGENT 与架构图 08；项目内另留 CLOUD/部署备忘，凭据禁止进文档样例。
若附件进私有对象存储且页面反复读图：必读 [object-store-media-cache.md](object-store-media-cache.md)（能力键 `object_store_media_cache`），稳定读图地址、本机缓存、列表缩略图、打印 HTML 留本机、上传根相对路径写入前后端 AGENT、数据说明书与部署说明。
若有一键打包升级：必读 [deploy-ops.md](deploy-ops.md)，config 深合并、静默切换与失败回滚、SSH 流式日志、上传进度、部署节点选择、管理与首次配置写入 admin AGENT；与容灾册叠加、不互相替代。
若用户需要合同 PDF 岗位脱敏或仓储货位空间可视化：按 [capabilities.md](capabilities.md) 推荐候选方案，选用后写入选型表、对应架构边界和验收项；能力库中的 Demo 经验不等同生产能力，且不触发 `init.py` 生成代码。

同时在 `SELECTION.md` 与 `SELECTION.json` 的 `engineering` 中登记工程工具、skills（名称 + 触发条件 + 可用性）和研发工作流（路径 + 阶段 + 审查方式）；不得把「使用某技术/skill」当成完整选型。
**默认伴生 skills（硬）**：必装 ponytail（马尾辫）、grill-me、grilling、find-skills、karpathy-guidelines、codebase-design；按 [companion-skills.md](companion-skills.md) 写入 `engineering.skills.required`，并跑 `scaffold/check-companion-skills.py`（缺项列出，获准安装时再用 `install-companion-skills.sh`）。「列表有名」但断链/不可读 = 未装好。完成准则：13 轴无空格；工程工具、skill 与工作流已定案并映射到 AGENT/验收入口；伴生自检通过；前后矛盾已消解。

**企业后台**按 [企业业务指南](enterprise-delivery.md) §1 确定首条业务链，并按 [若依架构本质](ruoyi-essence.md) 先立身份与授权底座，再按风险选读。把结论写回现有 13 轴和图，按 §6 生成对应规则。影响授权、资金和迁移的未决事项阻塞相应定案，禁止以原型默认补齐。

### 4. 锁定 archetype

从 [archetypes.md](archetypes.md) 选一；没有则提议新原型名并列出相对最近原型的差分，再生成。

### 5. 出标准图（硬闸门）

1. 读 [diagrams/README.md](diagrams/README.md) 必出清单、**质量闸门**、状态枚举与 Mermaid 约束。
2. 用 `diagrams/0N-*.md` 模板；**Mermaid 内禁止残留 `{{…}}`**（会导致渲染失败）。
3. 写入目标项目并**按真实项目替换节点**（逆向须贴模块/schema/路径，禁止长期玩具图）。
4. 索引每图必须写状态：`测试骨架` / `骨架` / `与现状一致` / `过期` / `N/A`。
5. 轻原型可 N/A；`erp-go-vue-pg` 九幅全要。
6. **活文档**：此后开发中架构图随边界变化同轮完善，见 [living-docs.md](living-docs.md)。

完成准则拆两层：
- **目录齐**：必出文件存在、占位已清、Mermaid 可预览、与选型边界/AGENT 路径不矛盾。
- **图质量通过**：仅当状态为 `与现状一致`（测试快照允许停在 `测试骨架`，但**禁止**把目录齐写成「全部通过」）。

### 6. 生成 Harness

先读 [constraint-engineering.md](constraint-engineering.md)，按模板生成并以项目事实补全（占位符用选型事实替换）：

| 文件 | 何时生成 |
|---|---|
| `AGENTS.md` | 始终 |
| `agent/AGENTS-继承准则.md` | **始终**（§2/§3/§4 全文，含改既有能力/先后成果/定稿锁/未提交保护/排障/结晶，模板 `AGENTS.inherited.md`） |
| `agent/AGENTS-前端.md` | 有前端界面（包括 light 单页；按技术栈使用对应前端模板）；须含**全局基底样式** |
| `agent/AGENTS-后端.md` | 有独立后端 |
| `agent/AGENTS-侧车.md` | 开了 Python 侧车（`backend.sidecar`） |
| `agent/AGENTS-轻后端.md` | 轻后端原型（`light`） |
| `agent/AGENTS-数据.md` | 有持久化库 |
| `agent/AGENTS-测试.md` | 始终 |
| `agent/AGENTS-研发流程.md` | 始终（含约束结晶完成审查勾项） |
| `agent/AGENTS-流程.md` | 有跨模块长链 / 长进度条时**项目内全文**（模板 `AGENTS.flow.md`）；**禁止**根文件写「见 skill flow-family」 |
| `admin/AGENTS.md` | **始终**；开发侧自留地根约束（目录可留空，但运行包必须排除） |
| `docs/项目特化/README.md` | **始终**（可先空表）；与架构 AGENT 隔离 |
| `docs/QA手册/README.md` | **始终**；踩坑复盘库（通用模式索引 + 项目追加） |
| `docs/约束登记表.md` | **始终**；固定约束域逐项定为适用/暂缓/不适用，并登记唯一入口与验证方式 |
| `admin/scripts/check-agreed-ui-defaults.py` | **始终**；已定案交互/样式基底闸；新定案同轮登记 |
| `admin/scripts/check-picker-header-pin.py` | **始终**（无 Vue 表则闸门跳过）；选择器/可滚清单表头固定；项目登记表壳类名与树表头 css |
| `admin/scripts/check-sealed-locks.py` | **始终**；定稿锁硬闸；登记 `admin/sealed/registry.yaml`；解锁 `admin/sealed/active-unlocks.yaml`；入锁/解锁须先询问 |

分层 AGENT 深度见 [scaffold.md](scaffold.md)：**前端/后端/测试/数据/研发流程**均须采用匹配原型的职责模板（目录或类别表 + 存放路径 + 禁令），禁止缩成摘要；随后必须用实际目录、API/函数/配置、触发条件和反例补成项目规则，不能把模板中的举例留作定案。轻后端的单页前端和测试职责分别使用 `templates/AGENTS.frontend-light.md`、`templates/AGENTS.test-light.md`，不得套用 Vue 或 ERP 测试假设；有独立前后端时再使用对应工程横切表（见 [frontend-engineering.md](frontend-engineering.md)、[backend-engineering.md](backend-engineering.md)）。

根文件必须：**0. 按需加载表**（含 `agent/AGENTS-继承准则.md`）、**0.2 经验准则完整继承**、文档唯一入口、技术边界、顾问立场、指向分层 AGENT。继承准则须为 §2/§3/§4 **全文**（见 [global-agents.md](global-agents.md)、[templates/AGENTS.inherited.md](templates/AGENTS.inherited.md)），禁止摘要冒充。
按需加载表必须含：分层 AGENT、架构图、双说明书、已有金样 PRD、测试/流程/admin；大文件写明 grep 再读。

企业项目把已证实的守卫和反例写入对应分层 AGENT，登记触发条件、真实函数或 API 和验证入口。测试用例留在模块 PRD 的约定目录，架构 AGENT 只指向项目内入口。参考 [企业用例表](templates/企业业务验收.md) 选取适用行。

**禁止静默覆盖**：目标已有 `AGENTS.md` 时，先 diff 报告，经用户确认再写。

始终创建 `docs/项目特化/README.md`；根 AGENTS **只链入口**，词表/ROLE 细表/脚本清单等写入特化目录（见 [project-specific.md](project-specific.md)）。

所有有持久化数据的项目：根 AGENTS 写入双说明书唯一入口；ERP 类另写**流程族 A–H 摘要**（或项目内流程专册指针）和**模块金样入口（可先占位）**。其余见 [extensions.md](extensions.md) 索引，勿把样板 ERP 业务词表全文打进绿场模板。

### 6.5 生成项目骨架与技术栈代码（绿场硬闸门）

1. 把选型结果写成目标项目根下的 `SELECTION.json`；客户说明书非默认路径时，在 `documentation.database` / `documentation.formulas` 登记项目内相对路径。
2. 在沙箱目录先跑：`python3 <skill>/scaffold/init.py --selection SELECTION.json --target <沙箱>`。它始终创建统一根目录、`admin/AGENTS.md`、浏览器验收入口和 `CLAUDE.md → AGENTS.md` 软链；有数据库选型时提供两份说明书骨架，已存在文件不覆盖。
3. 客户已有说明书时登记并沿用客户文件，不以模板或 xterp 规则覆盖；其余选型表、根/分层 AGENTS、架构图和项目特化文档由 Agent 按模板补齐。
4. 运行 `check-harness.py` 验根级目录及 Harness，用户点名交互验收后再运行 `verify.py`（默认有头浏览器）验技术栈构建、测试、健康检查和浏览器冒烟。
5. `init.py` 不覆盖已存在的前后端目录；逆向/已有仓不跑 init，只按 `scaffold/*.md` 增量表核对差异并报告。
6. 生成后把分层 AGENT 的目录树与实物对齐（`check-harness.py` 会查）。

运行验收以 `verify.py` 退出码 0 为准（构建、单测、健康检查、浏览器冒烟全过）。未点名时先做构建与单测，运行验收列为未验证。

### 7. 完整架构自检

企业系统从首条链的实际入口反查权限、计算和异常结果。确认适用项在项目里可定位到实现、反例与证据。业务验收与脚手架验证分别判定。

先跑 `python3 <skill>/scaffold/check-companion-skills.py`（伴生 skill 可读；安装权限同第 3 步），再跑 `python3 <skill>/scaffold/check-harness.py --target <项目根> --render`，退出码 0 才进入下列人工项；脚本已覆盖的项不再人工打勾。`--render` 用真实 mermaid 在浏览器里渲染每一块架构图，语法错误逐条报出。

- [ ] 选型表 13 轴填齐；`SELECTION.json` 已生成
- [ ] `check-harness.py` 根级骨架与 Harness 检查通过；有受支持技术 adapter 时 `verify.py` 通过
- [ ] 未支持的技术栈明确标「仅方案，未支持生成/运行验证」；不得假报脚手架可用
- [ ] **架构图目录齐**：必出齐全或 N/A 有理由；无残留 `{{`；Mermaid 可渲染
- [ ] **架构图质量**：索引状态诚实；未把 `测试骨架`/`骨架` 写成「全部通过」；生产开发须持续推到 `与现状一致`
- [ ] 根 AGENTS 链到架构图索引；活文档规则已登记（见 living-docs）
- [ ] **完整继承**：已生成 `agent/AGENTS-继承准则.md`（§2/§3/§4 全文）；根按需加载已登记；非摘要；A1 称呼已客户实填且无 `{{USER_ADDRESS}}` 残留
- [ ] 约束工程通过：登记表 14 域全覆盖（含技术栈/工具与 Agent/技能/工作流）；每域有适用结论、唯一入口和验证方式；并按 constraint-engineering.md 逐域对照选型、真实路径、职责规则和可复现验证；无待定/占位/无证据硬规则
- [ ] **项目内自洽**：根/分层 AGENT 无「见 skill xxx」外挂关键硬约束；流程专册（若适用）已落 `agent/AGENTS-流程.md`
- [ ] **成熟度 ≥ L3**：按 [constraint-baseline.md](constraint-baseline.md) 反证；用户举例≠全集
- [ ] **行为铁律**：改既有能力/先后成果+已交付清单/定稿锁/客户要求与验收标准硬守/未提交保护/排障/结晶/手术刀；根摘要已点名
- [ ] **测试硬闸**：唯一口径、开跑权、主题、断点双端（视口）、**已通过落档与步骤断点续测**、预填、真实进页、整包编译、测完即清已写入测试 AGENT（非一句摘要；两「断点」须分词）
- [ ] **样式基底**：前端 AGENT 有全局基底节；`styles` 含 margin 重置与 scrollbar-gutter；`check-agreed-ui-defaults` 可跑
- [ ] **表头固定**：前端 AGENT 含选择器/可滚清单表头固定；`check-picker-header-pin.py` 可跑
- [ ] **视觉语种（若触发）**：无 VI·要气质或重构前端视觉时，已有 `docs/前端风格调研.md` + `docs/前端风格选项板.html` + 择定后的 `DESIGN.md` / `frontend.design_md`（见 design-md-seed §5）
- [ ] **定稿锁**：`admin/sealed/registry.yaml` 与 `check-sealed-locks.py` 可跑；研发流程含询问入锁/解锁及**销解锁须先核对提交**；根摘要已点名
- [ ] **QA 手册**已建；未把业务模块词表塞进通用 AGENT
- [ ] `check-harness.py` 语义锚点通过（测试/流程/后端/E2E theme）
- [ ] 无平行副本（同一约束只一处）
- [ ] admin / 运行时边界与容器图、部署图一致
- [ ] 分层路径与后端/前端图一致
- [ ] 前端 AGENT：脚手架树 + 职责/存放路径 + 全站 UI 表 + PC/手机策略表 + 工程横切表（分页/异步竞态/队列/鉴权态/防抖防重/缓存）
- [ ] 后端 AGENT：完整脚手架树 + 分层/存放路径/禁令 + 工程横切表（并发锁/负载资源/性能/对抗审查）
- [ ] 测试 AGENT：工具入口 + 类别/维度/多帐表 + 脚本存放路径；含并发幂等、越权直调、限流、慢路径、脱敏留痕用例
- [ ] 数据 AGENT：模式表 + 双事实源 + ID/落表类别表 + 资产路径
- [ ] 研发流程 AGENT：阶段表 + 访谈默认 + 文档落点 + **活文档同轮更新** + 完成审查清单
- [ ] ERP：流程族/唯一进度事实已写入或显式「短链暂缓」
- [ ] 多人企业后台：已按若依架构本质核对身份域、功能权限、数据范围、会话失效与安全暴露面；图 03/05/06 能看出认证→授权→范围→业务；未把若依界面或默认技术栈当成本项目定案
- [ ] 有持久化数据：数据库说明书 + 公式说明书入口已登记；**开发中随改表/改算法同轮完善**（非一次生成了事）
- [ ] 字段命名：同一业务语义只有一个活动规范名；新增字段已查重并登记跨层映射/兼容别名
- [ ] 有第二域或已规划：模块金样入口已登记
- [ ] 已建 `docs/项目特化/README.md`；按需加载与文档入口已登记
- [ ] 架构 AGENT 无大段项目词表/ROLE 细表（特化内容在项目特化目录）

适用项未通过不得宣称完整交付。**目录齐 ≠ 图质量通过 ≠ 活文档已跟开发。** 有反馈或事故时还须按 `learning-loop.md` 保留脱敏事实、原验收口径、根因和复验结论，并明确经验是否只适用于本项目。

### 8. 提交验收清单

复制 [标准验收清单](templates/标准验收清单.xlsx) 到目标项目并填写概览、逐项结果与证据。新建项目验全部适用项，存量补齐写明与目标约束的差异，功能增量核本轮变更、受影响链路和前序回归，生产上线补齐部署与恢复验证。记录落目标项目 `log/` 或客户已指定的唯一验收入口，提交时附路径与版本。每项须有证据或注明失败、未验证、不适用的理由。有头交互遵守用户点名开跑，未执行须列待补验。通过条件按清单判定。

## 分支

- **绿场**：统一根级骨架、五类产物全部新建；受支持技术栈走对应 init adapter，未支持栈不得伪称可运行。
- **逆向（已有仓）**：读现有 AGENT/目录/依赖 → 填表 → 出图 → diff harness；默认不覆盖。
- **增量**：只改声明要动的轴与对应图，其余不动。
