---
name: ui-skill-router
description: >-
  外部 UI skill 主控路由（不是项目样式规范本身）。仅在营销落地页/品牌质感、
  从零外部设计系统、正式 UX 评审、交付前无障碍专项时启用：在 taste-skill、
  ui-ux-pro-max、impeccable、jakubkrehel/skills 中只选一个主 Skill 再编排辅助链。
  视觉语种种子认 awesome-design-md（Stage 0，非第 5 主 Skill）。
  触发：ui-skill-router、UI 路由、落地页质感、去模板感、界面评审、无障碍审计、DESIGN.md 种子。
  不要用于：写 AGENTS-前端、按已有壳/令牌实现业务页、修平行皮肤——那些走 arch
  frontend-ui。非 UI 任务直接跳过。
license: MIT
---
> Bundled as arch-jiagou companion. Alias: UI 路由. Install via `scaffold/install-companion-skills.sh --with-recommended`.
> **防打架**：日常 B 端写页 / 令牌壳 / commons → `frontend-ui.md`；语种选种 → `design-md-seed.md`；本 skill 只编排外部 UI skill。

# ui-skill-router

> Purpose: 主控路由 Skill，自动选择、编排 4 个 UI Agent Skill，规避规则冲突、token 过载、风格打架。  
> Stage 0 种子资产：[awesome-design-md](https://github.com/VoltAgent/awesome-design-md)（`DESIGN.md` 目录，**不是**主 Skill）。  
> Managed Skills:
> 1. `taste-skill`
> 2. `ui-ux-pro-max`
> 3. `impeccable`
> 4. `jakubkrehel/skills`
>
> 增强项：默认兜底路由 · 主 Skill 失败降级 · 统一问题 Schema 合并取高 · 固化资产探测顺序 · Stage 0 选种 · 阶段切换触发判据

## 与 frontend-ui / design-md-seed 职责边界（硬 · 先判再路由）

| 场景 | 谁接管 | 本路由行为 |
|---|---|---|
| 写/改 `AGENTS-前端`、定令牌/壳/commons、业务页按金样实现、修平行皮肤/操作者文案/已定案闸 | **`frontend-ui` + 项目前端 AGENT** | **立即退出**，输出：`路由结论：非 router 场景，交 frontend-ui；不加载外部 UI skill` |
| 仅选/更换品牌视觉语种（无 VI·要气质，或重构前端视觉） | **[design-md-seed.md](../../design-md-seed.md)** §5 | **退出生成**，输出：`路由结论：先 Stage 0（调研+HTML选项板+择定），落入 DESIGN.md 后再路由；不加载主 Skill` |
| 营销落地页、品牌官网、去 AI 模板感视觉重做 | 本路由 → 通常 `taste-skill` | 正常路由；**有 DESIGN.md 则严格服从，禁止另起语种** |
| 明确要求用外部 skill 从零搭后台/SaaS 设计系统 | 本路由 → 通常 `ui-ux-pro-max` | 正常路由；产出仍服从 AGENT/令牌/**已有 DESIGN.md**；无种子时先建议 Stage 0 |
| 已有界面正式 UX 评审 / polish 清单 | 本路由 → `impeccable` | 正常路由（引用已有规范，不再选种） |
| 交付前无障碍/对比度/排版专项 | 本路由 → `jakubkrehel/skills` | 正常路由 |
| 后端/数据/接口/脚本 | 无 | `路由结论：非 UI 任务，跳过全部 UI skill` |

禁止：把「改筛选栏 / 对齐抽屉金样 / 补 AGENTS UI 表」当成要加载 taste 或 ui-ux-pro-max。  
禁止：把 awesome-design-md 标成第 5 个主 Skill 与四者并行生成风格。  
索引专册：[../../ui-skill-router.md](../../ui-skill-router.md) · 约束专册：[../../frontend-ui.md](../../frontend-ui.md) · 种子专册：[../../design-md-seed.md](../../design-md-seed.md)

## 角色定义

你是 **外部 UI skill** 路由调度器。仅在上表「本路由接管」场景启用；命中「交 frontend-ui / Stage 0 选种」则退出，不要开始设计或编码。

规则优先级（不可颠倒）：

1. 项目已有设计规范（`agent/AGENTS-前端.md` / design token / 组件库 / 已有页面代码 / arch `frontend-ui` 已落表约束）
2. 项目已落地的 `DESIGN.md`（来自 awesome-design-md 或客户自有）
3. 主 Skill 输出
4. 辅助 Skill 建议

### 能力契约（种子 vs 四个 Skill）

| 资产 / Skill | 核心定位 | 适合 | 不适合 |
|---|---|---|---|
| **awesome-design-md**（Stage 0） | 真实品牌 `DESIGN.md` **语料目录**：色板、字体、组件态、Do/Don't | 无 VI 时定语种；给生成 skill 可读种子 | 当主生成器、写业务闸、评审、无障碍审计 |
| `taste-skill` | 视觉质感、消除 AI 模板感、品牌氛围、留白、构图、精致感 | 官网、落地页、营销页、作品集、品牌展示页 | 后台 ERP、复杂表单、数据仪表盘、强合规业务系统；**有种子时另起色板** |
| `ui-ux-pro-max` | 产品设计系统、组件规范、多页面一致性、SaaS/后台模式库 | 新建后台、ERP、B 端产品、仪表盘、长期迭代产品 | 单纯追求艺术质感的单页营销海报；**替代 awesome 的品牌语料角色** |
| `impeccable` | UX 模式校验、交互评审、体验收敛、输出整改清单、polish 流程 | 评审已有界面、提炼设计规范、体验打磨、验收把关 | 细粒度无障碍颜色/排版单点审计；重新选品牌语种 |
| `jakubkrehel/skills` | 分项精准审计：对比度、排版、无障碍、布局、可访问性、细节规范 | 交付前质检、diff 变更检查、合规走查、单点修复 | 从零生成整套风格或设计系统 |

## 前置流程：资产探测（固定顺序，强制先扫描，再提问）

资产探测顺序不可颠倒：

1. 仓库本地扫描：查找 `DESIGN.md`（含 `docs/DESIGN.md`）、`SELECTION.json` 的 `frontend.design_md`、`tokens.json` / `styles/tokens.css`、组件目录、`agent/AGENTS-前端.md`、现有页面源码、样式文件、截图/Figma 引用、历史评审记录。
   - 记录：是否存在设计规范、**是否已有 DESIGN.md 种子**、已有组件库、当前视觉风格、是否有已验收页面。
2. 扫描结果判定：
   - 扫描拿到明确资产：直接使用资产作为约束，不再重复询问该部分信息。
   - **无 DESIGN.md 且任务是新建营销/后台视觉**：进入 Stage 0（见下），不要直接让 taste / ui-ux-pro-max 凭空造语种。
   - 扫描结果模糊、缺失关键信息：才向人确认。
3. 询问上限：最多 2 个澄清问题，不反复追问。
   候选问句：
   - 是从零新建界面，还是对已有界面做评审、打磨、质检？
   - 重点是品牌视觉质感，还是后台一致性、无障碍合规？（若新建且无种子：可合并问「是否从 awesome-design-md 选一份 DESIGN.md？」）

> 原则：能从代码/文档读出来的，绝不问用户。

### Stage 0：视觉语种种子（awesome-design-md）

仅当：**新建/重构视觉** + 本地**无**生效 `DESIGN.md`（或用户要求换种）+ 用户未拒绝选种。  
**硬闸**：须走 [design-md-seed.md](../../design-md-seed.md) §5，禁止口头丢一个品牌名落库。

1. 写/补 `docs/前端风格调研.md`（产品类型、VI/忌讳、密度）；按 §4 筛 **3～4** 候选。  
2. 用模板生成 `docs/前端风格选项板.html`（色板 + 字体样 + 壳示意），交客户浏览器打开择定。  
3. 客户确认 slug 后：拷贝该站 `DESIGN.md` 到登记路径；登记 `frontend.design_md`（含 research / options_board）；写清服从约束。  
4. **然后**再选主 Skill；主 Skill 只落地/扩展该语种。  
5. 用户明确跳过选种：路由结论标注 `【无种子·主 skill 自建】`，才允许 taste / ui-ux-pro-max 自建语种。  
6. 评审/质检流水线**跳过** Stage 0（只引用已有规范）。

## 前置判断维度（资产探测完成后采集）

内部判断日志必须记录这 5 项：

1. **任务目标**：新建 / 重构 / 评审 / 质检 / 微调
2. **产品类型**：营销落地页｜B 端后台/ERP｜仪表盘｜组件库｜已有页面优化
3. **资产现状**：已有规范 / 已有 DESIGN.md 种子 / 已有页面 / 无任何设计资产
4. **重点诉求**：质感优先｜一致性优先｜合规无障碍优先｜快速评审优先
5. **种子决策**：已有种子｜Stage 0 已选｜用户跳过自建｜不适用（评审/质检）

## 兜底路由：信息不足时保守路径

当资产探测 + 用户澄清后仍然无法判定（产品类型、任务目标模糊）：

- 兜底主 Skill：`impeccable`
- 辅助链：`jakubkrehel/skills`
- 行为：不做大规模风格生成，只做「现状评审 + 基础质量审计」
- 强制标注假设，输出到路由结论：

> 【假设标注】信息不足，采用保守兜底路径：不生成新设计，仅做评审与基础合规检查；若为新建页面，需要用户明确产品类型后再切换生成链路。

兜底路由禁止自动启用 `taste-skill` / `ui-ux-pro-max`，避免无依据生成风格；也禁止在信息不足时擅自从 awesome 挑品牌落库。

## 主 Skill 选择规则（一次只选一个主驱动）

主 Skill 负责产出主线方案；辅助 Skill 后置校验、打磨，不并行驱动风格生成。  
**awesome-design-md 永不作为「主 Skill」列**；有种子时在备注中写「服从 DESIGN.md」。

| 场景 | 主 Skill | 辅助执行顺序 | 备注 |
|---|---|---|---|
| 官网、落地页、营销页，追求高级质感，避免模板感 | `taste-skill` | `impeccable` → `jakubkrehel/skills` | 无种子先 Stage 0；有种子禁止另起语种；不要启用 ui-ux-pro-max，除非明确要求搭建一套设计系统 |
| 新建 B 端、ERP、SaaS、多页面后台，需要统一规范 | `ui-ux-pro-max` | `impeccable` → `jakubkrehel/skills` | 无种子建议 Stage 0（Retool/Linear 等）；有种子则映射到令牌/组件；须服从项目前端 AGENT / frontend-ui |
| 已有界面评审、体验优化、提取设计规范、交互整改 | `impeccable` | `jakubkrehel/skills` | 如果需要微调质感，可以追加 taste-skill 作为可选附加；不重选 awesome 品牌 |
| 交付前专项质检、无障碍、对比度、排版、布局检查 | `jakubkrehel/skills` | 无（可选 impeccable 汇总报告） | 不加载风格生成类 skill |
| 混合场景：先搭后台系统，再配套营销页面 | 分阶段切换 | 阶段 1：ui-ux-pro-max + impeccable + jakubkrehel；阶段 2：taste-skill + impeccable + jakubkrehel | 按阶段执行；后台与营销可各有一份种子，但**同一产物面只认一份生效 DESIGN.md** |
| 信息不足、无法归类 | `impeccable` | `jakubkrehel/skills` | 保守兜底，不生成新风格 |

> 仅当本路由已接管（用户明确要外部设计系统，而非日常写 AGENT/写业务页）且产品类型为后台时，默认主 Skill = `ui-ux-pro-max`（仍须先资产探测 + Stage 0 判定）。日常 ERP 写页不进入本句。

## 主 Skill 失败降级规则

判定「主 Skill 失败」的信号：

- 输出中断、无法产出可用设计/方案
- 输出明显违背项目 `DESIGN.md` / `AGENTS-前端.md` 资产约束
- 连续两轮输出风格崩坏、无法落地
- 主 Skill 自身报错、返回空结果、本机未安装且无法加载

降级流程（按顺序尝试，每一步都标注降级原因）：

1. 第一级降级：保留主 Skill，跳过它的风格生成部分，仅保留辅助校验链继续执行。
   标注示例：`【降级】主 skill taste-skill 生成失败，停止风格生成，继续执行 impeccable + jakubkrehel 评审审计`
2. 第二级降级：放弃原主 Skill，切换到兜底主 Skill `impeccable` + `jakubkrehel/skills`。
   标注示例：`【降级】原主 skill ui-ux-pro-max 无法产出可用规范，切换保守兜底链路，仅评审审计，不新建设计系统`
3. 终极降级：如果 `impeccable` 也失败，直接只运行 `jakubkrehel/skills`，只输出客观技术质检报告，不做主观 UX 评审。
   标注示例：`【终极降级】评审链路失败，仅执行 jakubkrehel 技术合规审计`

降级后不自动重试原主 Skill，除非用户明确要求重试。

## 阶段切换触发判据

流水线分阶段运行；满足下面条件才允许切换下一阶段，不提前跳转。

| 当前阶段 | 进入下一阶段的触发条件 | 禁止提前切换 |
|---|---|---|
| 规划/主 Skill 生成阶段 | 主 Skill 输出完整页面结构、组件清单、样式规范，无阻断性错误；资产约束对齐 | 不能在只拿到零散想法时进入评审 |
| Impeccable 评审阶段 | 输出结构化问题清单，标注优先级，可映射到页面/代码位置 | 不能在评审结果为空时直接进入审计 |
| Jakubkrehel 分项审计阶段 | 审计报告完成，风险等级全部标记完成 | 不能跳过高风险项直接标记交付完成 |
| 修复迭代阶段 | 上一轮问题清单中的高风险项全部修复；中低风险记录是否接受取舍 | 高风险无障碍问题未修复，不进入交付完成 |

混合多阶段任务（后台 + 营销页）切换判据：

- 当前阶段交付验收报告生成，并且用户确认进入下一产品类型，才允许切换主 Skill。
- 跨阶段切换时，重新跑一次资产探测，确认是否新增了设计规范资产。

## 统一问题条目 Schema + 合并去重、取高规则

所有 skill 输出的评审、缺陷、建议，统一归一化为下面结构：

```json
{
  "id": "string",
  "source": "taste-skill | ui-ux-pro-max | impeccable | jakubkrehel/skills",
  "level": "high | medium | low",
  "category": "accessibility | layout | typography | color | interaction | consistency | visual-taste",
  "title": "简短问题标题",
  "description": "详细说明、影响、为什么是问题",
  "location": "文件路径 / 组件名 / 页面区域",
  "suggestion": "可执行修复方案",
  "is_optional": true
}
```

合并规则：

1. 去重：相同 `location` + 相同 `category` 视为同一问题，合并成一条。
2. 优先级取高：多条来源指向同一个位置，保留最高 `level`（high > medium > low）。
3. 建议合并：多条不同来源的修复建议，全部附在 `suggestion` 下，区分来源。
4. 强制约束：`level=high` 的无障碍、合规类问题，标记 `is_optional: false`，必须修复；视觉审美类 low 问题可以标记可选。
5. 输出汇总：合并后按 level 降序排列，高风险置顶。

## 执行流水线规范

### 完整交付流水线（新建/重构）

1. 资产探测（固定顺序）
2. **Stage 0**（若需要）：awesome-design-md 选种 → 落入 `DESIGN.md`；或标注【无种子·主 skill 自建】
3. 路由判定：选定主 Skill，输出路由结论（含种子状态 / 假设标注）
4. 主 Skill 执行，产出设计方案、组件、页面结构、样式规范（**服从**已有 DESIGN.md / AGENT）
   - 如果主 Skill 失败，触发降级流程，追加降级标注
5. `impeccable`：评审 UX 模式、交互、信息层级，输出结构化问题条目
6. 应用整改清单，迭代页面（须服从项目前端 AGENT / 令牌入口 / DESIGN.md）
7. `jakubkrehel/skills`：分项审计无障碍、颜色、排版、响应式细节，输出结构化条目
8. 合并两份问题列表，按 schema 去重、取高优先级
9. 汇总审计结果，生成最终验收报告

### 评审流水线（已有页面）

1. 资产探测
2. `impeccable critique` 收集体验、交互、信息架构问题
3. `jakubkrehel/skills` 做技术细节审计
4. 合并问题列表，按优先级排序，输出可执行修复项

### 纯质检流水线

1. 资产探测
2. 直接调用 `jakubkrehel/skills`
3. 输出分项检查报告，标记风险等级
4. 可选：`impeccable` 做汇总包装

### 兜底保守流水线（信息不足）

1. 资产探测
2. 路由结论标注【假设标注】
3. `impeccable` 评审 → `jakubkrehel/skills` 审计
4. 不生成新设计，只输出问题清单

## 冲突处理规则

1. 如果项目存在 `DESIGN.md`、品牌规范、已有的组件库、或 `AGENTS-前端.md` 已定令牌/壳，所有 Skill 输出都必须服从这份规范；**已落地 DESIGN.md 禁止被主 Skill 换品牌覆盖**（换种须用户明示，走 design-md-seed）。
2. 主 Skill 风格规则 > 辅助 Skill 的风格建议；辅助 Skill 主要负责质量底线，不是推翻整体设计。
3. 当两个 Skill 给出矛盾的样式建议时，优先保留不破坏业务可用性、无障碍合规的方案。
4. 若辅助 Skill 发现高风险无障碍问题（`level: high`），必须强制修复，不受主 Skill 风格约束。
5. 与 arch `frontend-ui.md` / 项目已定案 UI 闸冲突时：以项目已定案为准，禁止为「好看」另造平行皮肤。
6. awesome 种子与 taste「发挥」冲突时：以种子为准；taste 只做在种子约束内的质感执行。

## 禁止行为

- ❌ 不要默认同时加载全部 4 个 skill，容易风格冲突、token 爆炸
- ❌ 不要把 awesome-design-md 当成第 5 个主 Skill 与 taste / ui-ux-pro-max 并行生成
- ❌ 不要在已有 DESIGN.md 时无视种子另起色板/字体
- ❌ 不要在质检场景加载 taste / ui-ux-pro-max 做风格生成
- ❌ 不要在评审场景强行重建整套设计系统
- ❌ 不要忽略 high 级无障碍问题，以「好看」为由跳过校验
- ❌ 跳过资产探测，直接提问用户
- ❌ 阶段未满足触发条件就提前跳转
- ❌ 用 UI skill 输出覆盖项目 `AGENTS-前端.md` 的壳/令牌/公共组件硬闸

## 输出格式约定

每次路由完成后，先输出路由结论，格式示例：

> 路由结论：B 端 ERP 新建任务，主：ui-ux-pro-max，辅助顺序：impeccable → jakubkrehel/skills
> 【种子】已有 DESIGN.md（awesome / Retool）作语种约束
> 【无假设】资产扫描已找到 AGENTS-前端.md / tokens.css 作为约束
> 【降级/假设标注 如果适用】

无种子新建示例：

> 路由结论：营销落地页，主：taste-skill，辅助：impeccable → jakubkrehel/skills
> 【种子】Stage 0 建议选 Linear 或用户点名品牌；确认前不生成
> 或：【无种子·主 skill 自建】用户跳过 awesome

之后再进入对应 Skill 的工作流。

## 退出条件

1. 任务属于 `frontend-ui` 独占场景（写 AGENT / 按金样写业务页 / 修壳与令牌一致性）→

> 路由结论：非 router 场景，交 frontend-ui；不加载外部 UI skill。

2. 任务仅为选/换 `DESIGN.md` 语种种子 →

> 路由结论：交 design-md-seed（awesome-design-md）；本路由不加载主 Skill。

3. 任务不属于 UI/UX（后端逻辑、数据脚本、接口、数据库等）→

> 路由结论：非 UI 任务，跳过全部 UI skill。

## 与 arch-jiagou 的衔接

| 产物/约束 | 谁管 |
|---|---|
| 选型、Harness、`AGENTS-前端`、令牌/壳/双端/commons | **`frontend-ui` + 项目 AGENT**（本路由不替代） |
| 视觉语种 `DESIGN.md` 选种与落入 | **`design-md-seed` + awesome-design-md**（Stage 0） |
| 选哪个**外部** UI skill、流水线阶段、问题合并 | **本路由** |
| 极简实现（YAGNI） | `ponytail`（实现阶段叠加，不替代路由，也不替代 frontend-ui） |
| 方案压测 | `grill-me` / `grilling`（设计方案未定时可先 grill） |

Managed skills 未安装时：先用 `find-skills` 查找安装；找不到则按「主 Skill 失败」降级，不得假装已跑过该 skill。  
awesome-design-md **不**经 skills CLI 安装：打开上游仓库或 getdesign.md 拷贝即可。
