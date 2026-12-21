---
name: arch-jiagou
description: >-
  架构选型落地与 Agent 约束方法。先用选型访谈题库定 13 轴选型表与架构原型，
  再生成标准架构图套装（docs/架构图 01–09 Mermaid）、分层 AGENTS.md 约束（Agent Harness），
  并用「官方 init + 经验增量」生成可运行的项目脚手架（Vue 3 + Element Plus、GoFrame、Python 侧车、轻后端），
  配套 verify 验收与 check-harness 机器自检。适用：新项目定栈与目录、存量项目补齐 AGENTS 与架构图、换栈前选型。
  点名使用：arch-jiagou、架构选型、选型访谈、生成 AGENTS、架构图套装、agent harness、项目脚手架、Web Push、手机 PDF、钉钉企业应用、数据容灾、异地备份、部署深合并、动生产库、修数底账、updated_at、马尾辫、ponytail、grillme、伴生 skills、DESIGN.md、awesome-design-md、视觉语种种子。
disable-model-invocation: true
---

# arch-jiagou

核心目标是**规范架构、规范选型、规范约束工程**：按场景定架构和技术栈，把项目规则写成可执行、可追溯、可验收的约束包，并附标准架构图。缺少任一核心产物 = 选型未完成。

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

## 何时用

- 新项目定技术栈 / 目录 / 约束
- 已有项目要补齐或回写 `AGENTS.md` 树与架构图
- 换栈、加授权锁机、加部署自留地前先选型

## 产物（缺一不可）

绿场默认交付选型、完整根级骨架、Harness、架构图和技术栈代码脚手架。根级骨架对所有原型固定；技术栈代码仅在有对应 adapter 时可运行生成，未支持的原型必须明确标注「仅方案，未支持生成」，不得把文档方案说成可运行脚手架。

1. **选型表**：13 轴每轴唯一选定 + 一句代价/否决（见 [axes.md](axes.md)）；同时输出 `SELECTION.json` 供脚手架脚本读取（字段见 [interview.md](interview.md) D 节）
2. **标准架构图**：写入目标项目 `docs/架构图/`（见 [diagrams/README.md](diagrams/README.md)）
3. **完整约束工程**：根 `AGENTS.md` + 按需分层 `agent/AGENTS-*.md` + 必备 `admin/AGENTS.md` + `docs/约束登记表.md`；必须把选型/客户规范/仓库证据转成有触发条件、唯一入口、验证方式的项目约束（见 [constraint-engineering.md](constraint-engineering.md)）。仅复制通用模板不算完成。
4. **项目特化入口（与架构 Agent 隔离）**：`docs/项目特化/README.md`（见 [project-specific.md](project-specific.md)）——只登记/索引，**禁止**把特化正文写入架构 AGENT
5. **项目骨架与代码脚手架**：`init.py` 始终先生成统一根目录（`admin/`、`docs/`、`log/`、`scripts/`、`tests/`），再按选型运行已支持技术栈的官方 init + overlay；各栈由独立 adapter 定义。`verify.py` 验代码运行，`check-harness.py` 验目录与文档契约。详见 [scaffold/root.md](scaffold/root.md) 与对应栈说明。

架构、脚手架或功能开发交付时一并提交填写后的[标准验收清单](templates/标准验收清单.xlsx)。按第 8 步提交实际证据和结论。


## 按需读取（硬闸门）

1. **跑 skill**：遵守 [progressive-load.md](progressive-load.md) A 表；未触发勿整文件预读。
2. **产物 harness**：根 `AGENTS.md` 必须以「0. 按需加载」表开头（文件|职责|何时读）；大说明书须注明 grep 后再读 §。
3. 自检未含按需加载表或约束登记表未覆盖所有约束域 = 未完成。

禁止：只写散文不做定案；把业务 PRD 细则抄进通用 AGENT；在多处平行复制同一约束。

## 步骤

### 0. 对齐 GitHub 版本（分发后硬建议）

其他使用者从 GitHub 安装本 skill 后，须能与官方仓持续对齐。详见 [docs/安装与更新.md](docs/安装与更新.md)。

1. 确认本 skill 目录是 **git clone**（存在 `.git`，`origin` 指向 `https://github.com/zenglulu881206/arch-jiagou.git`）。zip / 无 git 拷贝 → 无法自动对齐，先按文档改装。
2. 有网络时先跑：`python3 <skill>/scaffold/update-skill.py`（落后则 fast-forward；已最新则无操作）。
3. 仅探测：`python3 <skill>/scaffold/update-skill.py --check`（落后退出码 2）。
4. **对齐的是 skill 本身**，不会自动改写使用者已生成的业务项目 harness；模板大变时按发版说明增量回写项目。

无网 / 用户拒绝更新：注明「未对齐官方」后可继续，但不得假装已是最新版。

### 1. 定场景

按 [interview.md](interview.md) A–I 节记录分岔答案：称呼与领域、部署位置、后端语言、架构形态、终端、数据、授权防泄漏、AI 接入、自留地；再用第 2 节联动规则推出默认值。  
**A1 称呼始终必问**：以客户实填写入 `identity.address`；「鲁大师」等只是举例，禁止用作者习惯/全局规则/未询问的举例称呼顶替。

若目标/验收仍模糊：先列澄清问题，**停止**出图与写 harness，直到可验收标准清楚（见「目标清晰与根因优先」）。

完成准则：按 interview.md「原型映射」能指出 1 个候选 archetype（见 [archetypes.md](archetypes.md)）；成功标准可检验；**A1 已实填**。

### 2. 访谈（≤5 题/轮）

读 [interview.md](interview.md)：按 archetype 默认值整表预填，只问「何时必须问」命中的题（**含 A1，始终**）。与金样同构的决策直接定案，禁止再拆访谈。用户说「按默认」**不得**跳过 A1。

完成准则：剩余开放题 ≤2（A1 必须已答），或用户对其余题说「按默认」且 A1 已有客户实填。

### 3. 填选型表

对 [axes.md](axes.md) 每一轴给出：**选定 / 否决项 / 代价一句**。加密见 [crypto-license.md](crypto-license.md)。

若项目有持久化数据：必读 [dual-source-docs.md](dual-source-docs.md)，按客户既有规范或底座模板建立唯一入口与字段词典；若为 ERP/多单据链，另读 [flow-family.md](flow-family.md)、[module-gold.md](module-gold.md)、[data-protection.md](data-protection.md)、[test-acceptance.md](test-acceptance.md)；若轴 13 选定开闭已登记业务能力，另读 [capability-assembly.md](capability-assembly.md)（设置页「能力装配」三分 Tab、四套同源；与 [capabilities.md](capabilities.md) 技术能力库分轨）；
有独立前端：读 [frontend-engineering.md](frontend-engineering.md)（分页 / 异步竞态 / 队列 / 鉴权态 / 防抖防重 / 缓存）；有独立后端：读 [backend-engineering.md](backend-engineering.md)（并发锁 / 负载资源 / 性能 / 对抗审查）。
选型表轴 1/2/6/9/10/11/12 写明升格范围。**清单均为举例，按场景扩展，禁止当成封闭枚举。**
若要做手机系统通知 / 主屏幕推送：必读 [web-push-pwa.md](web-push-pwa.md)，前后端 AGENT 写入投递总线、订阅跟账号、深链同口径；事件目录与 openPath 落项目特化，禁止把业务事件码抄进通用 AGENT。
若要做手机下载 PDF / 微信转发单据：必读 [mobile-print-pdf.md](mobile-print-pdf.md)（能力键 `mobile_print_pdf`），宽屏 print、窄屏 Headless PDF、CJK 字体与部署禁 snap 装浏览器写入前后端 AGENT 与部署说明。
若要做钉钉工作台免登或工作通知：必读 [dingtalk-corp-app.md](dingtalk-corp-app.md)（能力键 `dingtalk_corp_app`），四键配置、userid 映射、投递失败不回滚写入系统设置/消息 PRD 与后端 AGENT；项目内另留一份实施 SOP，Secret 禁止进文档样例。电脑端打印还须核客户端「链接/工作台页外开」（§4.1），否则 openLink 会吞成端内页。
若有生产持久化库、整库清空或跨机同步：必读 [data-disaster-recovery.md](data-disaster-recovery.md)（能力键 `data_disaster_recovery`），异地镜像 + 清空前定点包硬闸、密钥与库成对、镜像库名隔离写入 admin AGENT 与架构图 08；项目内另留 CLOUD/部署备忘，凭据禁止进文档样例。
若有一键打包升级：必读 [deploy-ops.md](deploy-ops.md)，config 深合并、静默切换与失败回滚、SSH 流式日志写入 admin AGENT；与容灾册叠加、不互相替代。
若用户需要合同 PDF 岗位脱敏或仓储货位空间可视化：按 [capabilities.md](capabilities.md) 推荐候选方案，选用后写入选型表、对应架构边界和验收项；能力库中的 Demo 经验不等同生产能力，且不触发 `init.py` 生成代码。

同时在 `SELECTION.md` 与 `SELECTION.json` 的 `engineering` 中登记工程工具、skills（名称 + 触发条件 + 可用性）和研发工作流（路径 + 阶段 + 审查方式）；不得把「使用某技术/skill」当成完整选型。
**默认伴生 skills（硬）**：必装 ponytail（马尾辫）、grill-me、grilling、find-skills、karpathy-guidelines、codebase-design；按 [companion-skills.md](companion-skills.md) 写入 `engineering.skills.required`，并跑 `scaffold/check-companion-skills.py`（缺则 `install-companion-skills.sh`）。「列表有名」但断链/不可读 = 未装好。完成准则：13 轴无空格；工程工具、skill 与工作流已定案并映射到 AGENT/验收入口；伴生自检通过；前后矛盾已消解。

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
| `admin/scripts/check-sealed-locks.py` | **始终**；定稿锁硬闸；登记 `admin/sealed/registry.yaml`；解锁 `admin/sealed/active-unlocks.yaml`；入锁/解锁须先询问 |

分层 AGENT 深度见 [scaffold.md](scaffold.md)：**前端/后端/测试/数据/研发流程**均须采用匹配原型的职责模板（目录或类别表 + 存放路径 + 禁令），禁止缩成摘要；随后必须用实际目录、API/函数/配置、触发条件和反例补成项目规则，不能把模板中的举例留作定案。轻后端的单页前端和测试职责分别使用 `templates/AGENTS.frontend-light.md`、`templates/AGENTS.test-light.md`，不得套用 Vue 或 ERP 测试假设；有独立前后端时再使用对应工程横切表（见 [frontend-engineering.md](frontend-engineering.md)、[backend-engineering.md](backend-engineering.md)）。

根文件必须：**0. 按需加载表**（含 `agent/AGENTS-继承准则.md`）、**0.2 经验准则完整继承**、文档唯一入口、技术边界、顾问立场、指向分层 AGENT。继承准则须为 §2/§3/§4 **全文**（见 [global-agents.md](global-agents.md)、[templates/AGENTS.inherited.md](templates/AGENTS.inherited.md)），禁止摘要冒充。
按需加载表必须含：分层 AGENT、架构图、双说明书、已有金样 PRD、测试/流程/admin；大文件写明 grep 再读。

**禁止静默覆盖**：目标已有 `AGENTS.md` 时，先 diff 报告，经鲁大师确认再写。

始终创建 `docs/项目特化/README.md`；根 AGENTS **只链入口**，词表/ROLE 细表/脚本清单等写入特化目录（见 [project-specific.md](project-specific.md)）。

所有有持久化数据的项目：根 AGENTS 写入双说明书唯一入口；ERP 类另写**流程族 A–H 摘要**（或指针 [flow-family.md](flow-family.md)）和**模块金样入口（可先占位）**。其余见 [extensions.md](extensions.md) 索引，勿把样板 ERP 业务词表全文打进绿场模板。

### 6.5 生成项目骨架与技术栈代码（绿场硬闸门）

1. 把选型结果写成目标项目根下的 `SELECTION.json`；客户说明书非默认路径时，在 `documentation.database` / `documentation.formulas` 登记项目内相对路径。
2. 在沙箱目录先跑：`python3 <skill>/scaffold/init.py --selection SELECTION.json --target <沙箱>`。它始终创建统一根目录、`admin/AGENTS.md`、浏览器验收入口和 `CLAUDE.md → AGENTS.md` 软链；有数据库选型时提供两份说明书骨架，已存在文件不覆盖。
3. 客户已有说明书时登记并沿用客户文件，不以模板或 xterp 规则覆盖；其余选型表、根/分层 AGENTS、架构图和项目特化文档由 Agent 按模板补齐。
4. 运行 `check-harness.py` 验根级目录及 Harness，再运行 `verify.py`（默认有头浏览器）验技术栈构建、测试、健康检查和浏览器冒烟。
5. `init.py` 不覆盖已存在的前后端目录；逆向/已有仓不跑 init，只按 `scaffold/*.md` 增量表核对差异并报告。
6. 生成后把分层 AGENT 的目录树与实物对齐（`check-harness.py` 会查）。

完成准则：`verify.py` 退出码 0（构建、单测、健康检查、浏览器冒烟全过）。

### 7. 自检

先跑 `python3 <skill>/scaffold/check-companion-skills.py`（伴生 skill 可读；缺则 `bash …/install-companion-skills.sh`），再跑 `python3 <skill>/scaffold/check-harness.py --target <项目根> --render`，退出码 0 才进入下列人工项；脚本已覆盖的项不再人工打勾。`--render` 用真实 mermaid 在浏览器里渲染每一块架构图，语法错误逐条报出。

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
- [ ] 有持久化数据：数据库说明书 + 公式说明书入口已登记；**开发中随改表/改算法同轮完善**（非一次生成了事）
- [ ] 字段命名：同一业务语义只有一个活动规范名；新增字段已查重并登记跨层映射/兼容别名
- [ ] 有第二域或已规划：模块金样入口已登记
- [ ] 已建 `docs/项目特化/README.md`；按需加载与文档入口已登记
- [ ] 架构 AGENT 无大段项目词表/ROLE 细表（特化内容在项目特化目录）

未勾满不得宣称完成。**目录齐 ≠ 图质量通过 ≠ 活文档已跟开发。**

### 8. 提交验收清单

复制 [标准验收清单](templates/标准验收清单.xlsx) 到目标项目并填写概览、逐项结果与证据。新建项目验全部适用项，存量补齐写明与目标约束的差异，功能增量核本轮变更、受影响链路和前序回归，生产上线补齐部署与恢复验证。记录落目标项目 `log/` 或客户已指定的唯一验收入口，提交时附路径与版本。每项须有证据或注明失败、未验证、不适用的理由。有头交互遵守用户点名开跑，未执行须列待补验。通过条件按清单判定。

## 分支

- **绿场**：统一根级骨架、五类产物全部新建；受支持技术栈走对应 init adapter，未支持栈不得伪称可运行。
- **逆向（已有仓）**：读现有 AGENT/目录/依赖 → 填表 → 出图 → diff harness；默认不覆盖。
- **增量**：只改声明要动的轴与对应图，其余不动。

## 参考

> 全册分两大板块：**〔A 架构设计〕** 从技术栈、业务流程、数据域、授权边界、部署拓扑等系统架构视角定边界；**〔B Harness 工程〕** 从 AI Agent 对话执行视角定约束（怎么读规范、怎么执行、怎么交差）。标注 **〔A/B〕** 为跨板块。

### A · 架构设计（系统架构视角）

- 决策轴：[axes.md](axes.md) 〔A〕
- 可复用技术能力库：[capabilities.md](capabilities.md) 〔A〕
- 原型：[archetypes.md](archetypes.md) 〔A〕
- 图套装：[diagrams/README.md](diagrams/README.md) 〔A〕
- 流程族 + 唯一进度：[flow-family.md](flow-family.md) 〔A〕
- 模块金样：[module-gold.md](module-gold.md) 〔A〕
- 双事实源：[dual-source-docs.md](dual-source-docs.md) 〔A〕
- 数据保护与落表：[data-protection.md](data-protection.md) 〔A〕
- 加解密授权：[crypto-license.md](crypto-license.md) 〔A〕
- 主屏幕 Web Push（苹果/PWA）：[web-push-pwa.md](web-push-pwa.md) 〔A〕
- 手机端 PDF 下载（Chrome Headless）：[mobile-print-pdf.md](mobile-print-pdf.md) 〔A〕
- 钉钉企业内部应用（免登/工作通知）：[dingtalk-corp-app.md](dingtalk-corp-app.md) 〔A〕
- 样式与 UI（项目壳/令牌/双端硬闸）：[frontend-ui.md](frontend-ui.md) 〔A〕
- DESIGN.md 视觉语种种子（awesome-design-md；Stage 0）：[design-md-seed.md](design-md-seed.md) 〔A〕
- 外部 UI skill 路由（落地页/评审/质检；日常写页不读）：[ui-skill-router.md](ui-skill-router.md) 〔B〕
- 前端工程横切：[frontend-engineering.md](frontend-engineering.md) 〔A〕
- 后端工程横切：[backend-engineering.md](backend-engineering.md) 〔A〕
- 动生产库修复纪律（备份·本地还原·Excel）：[prod-data-repair.md](prod-data-repair.md) 〔B〕
- 规范调研：[research-survey.md](research-survey.md) 〔A〕
- 对象约束：[audience.md](audience.md) 〔A〕
- 复用与手术刀：[surgical-reuse.md](surgical-reuse.md) 〔A/B〕
- 活文档：[living-docs.md](living-docs.md) 〔A/B〕

### B · Agent Harness 工程（Agent 对话执行视角）

- 分层 AGENT 深度门槛：[scaffold.md](scaffold.md) 〔B〕
- 项目约束工程方法：[constraint-engineering.md](constraint-engineering.md) 〔B〕
- 约束成熟度基线（反证审查全集）：[constraint-baseline.md](constraint-baseline.md) 〔B〕
- 约束结晶协议：[constraint-crystallization.md](constraint-crystallization.md) 〔B〕
- 通用踩坑经验（禁业务词表）：[pitfalls.md](pitfalls.md) 〔B〕
- 测试验收硬闸：[test-acceptance.md](test-acceptance.md) 〔B〕
- 项目根骨架与代码脚手架（统一目录 + 按栈官方 init + 增量）：[scaffold/root.md](scaffold/root.md)、[scaffold/vue3.md](scaffold/vue3.md)、[scaffold/goframe.md](scaffold/goframe.md)、[scaffold/python-sidecar.md](scaffold/python-sidecar.md)、[scaffold/light-python.md](scaffold/light-python.md)、`scaffold/init.py`、`scaffold/verify.py` 〔A/B〕
- 机器自检：`scaffold/check-harness.py`（含项目内自洽、行为铁律锚点） 〔B〕
- 选型访谈题库：[interview.md](interview.md) 〔A〕
- 按需加载：[progressive-load.md](progressive-load.md) 〔B〕
- 全局 AGENTS 结合：[global-agents.md](global-agents.md) 〔B〕
- 模板：[templates/](templates/) 〔B〕
- 项目特化隔离：[project-specific.md](project-specific.md) 〔B〕
- 测试与验收闸门：[test-acceptance.md](test-acceptance.md) 〔B〕
- 对照清单：[COMPARISON.md](COMPARISON.md) 〔B〕
- 演进扩展索引：[extensions.md](extensions.md) 〔A/B〕
- 配图：[系统架构图.webp](系统架构图.webp)、[流程泳道图.webp](流程泳道图.webp) 〔A/B〕
- 讲解幻灯片 `架构设计到AI落地-讲解.html`：只留作者本地，不随仓库发布 〔A/B〕
- 样板 ERP 金样：[examples/erp-sample.md](examples/erp-sample.md) 〔A/B〕
- 绿场 dry-run：[examples/dry-run-acme-quote/](examples/dry-run-acme-quote/) 〔B〕
- 样板 ERP 逆向测试快照：放在样板项目仓内（不替代根 AGENTS）〔B〕
