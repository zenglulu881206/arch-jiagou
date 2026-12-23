# DESIGN.md 视觉语种种子（awesome-design-md）

> **资产来源**：[VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)（MIT；百余份从真实站点提炼的 `DESIGN.md`）  
> **本专册只管**：何时选种子、**调研→可视化选项→择定**、怎么落入项目、与现有前端栈如何**分工不重叠**。  
> **不管**：项目壳/令牌硬闸（[frontend-ui.md](frontend-ui.md)）、外部 skill 主驱动编排（[ui-skill-router.md](ui-skill-router.md)）。

## 1. 一句话定位

| | 是什么 | 不是什么 |
|---|---|---|
| **awesome-design-md** | **可复制的视觉语种目录**：色板、字体阶梯、组件态、布局与 Do/Don't 写成 Agent 可读的 `DESIGN.md` | 不是可执行 skill、不是项目 Harness、不是评审/无障碍工具、不替代 Element Plus 等 UI 库选型 |

用法（官方同构）：调研后筛 3～4 份 → **HTML 选项板**供人择定 → 拷入项目根（或登记路径）`DESIGN.md` → 告诉 Agent「按本文件生成/对齐界面」。

## 2. 与现有前端栈分工（硬 · 防重复）

按**最擅长的一层**各管一段；禁止把 awesome 当第 5 个「主生成 skill」与 taste / ui-ux-pro-max 并行抢风格。

| 层 | 谁 | 最擅长 | 输入 | 产出 | 禁止越界 |
|---|---|---|---|---|---|
| **0 语种种子** | **awesome-design-md** | 真实品牌视觉深度：氛围、语义色、字体、组件态、响应式、反模式 | 产品类型 + 气质偏好 + **客户择定** | 项目内一份 `DESIGN.md`（+ 调研纪要 + 选项板） | 不写业务壳/commons、不跑 UX 评审、不发明项目闸门 |
| **1 项目硬约束** | **frontend-ui** + `AGENTS-前端` | B 端壳、令牌唯一入口、弹窗三类、双端、操作者文案、已定案 UI 闸 | 已定种子或 UI 库默认 | Harness + `styles/tokens` / commons | 不从零「创作品牌海报感」；不代替选种 |
| **2a 营销生成** | **taste-skill**（经 ui-skill-router） | 去 AI 模板感、品牌氛围、留白与构图 | 有种子则**严格服从**；无种子才自由发挥 | 落地页/官网方案与实现建议 | 有 `DESIGN.md` 时禁止另起一套色板/字体 |
| **2b 后台生成** | **ui-ux-pro-max**（经 ui-skill-router） | SaaS/ERP 组件规范、多页一致性、模式库 | 有种子则把种子**映射**到令牌与组件规范；无种子才自建系统 | 设计系统草案 / 页面结构 | 不覆盖 frontend-ui 已定壳与闸；不替代 awesome 的「品牌语料」角色 |
| **3 体验评审** | **impeccable** | UX 模式、信息层级、polish 清单 | 已有界面 + 规范资产 | 结构化问题清单 | 不重新选品牌语种 |
| **4 合规质检** | **jakubkrehel/skills** | 对比度、排版、无障碍、布局细节 | 已有界面 | 分项审计报告 | 不生成风格 |

**规则优先级（不可颠倒）：**

1. 项目 `AGENTS-前端` / frontend-ui 已定壳·令牌·闸  
2. 项目已落地的 `DESIGN.md`（来自 awesome 或客户自有）  
3. 主 UI skill 输出  
4. 辅助 skill 建议  

## 3. 何时用 / 何时不用

**用（升格为选型 / 重构硬步骤 · 须走 §5 全流程）：**

命中以下**任一**即强制：

1. **无客户 VI**（无色板/Figma/现成 `DESIGN.md`），且明确要品牌气质（「像 Linear / Retool…」，不要 AI 默认紫渐变）  
2. **用户要求重构前端视觉**（换皮、重定语种、大改观感；含已有种子要换种）

兼适用于：营销站/产品官网要明确气质；点名 awesome-design-md / getdesign.md /「先定 DESIGN.md」。

**不用（交给别层）：**

- 客户已给 VI / 现成 `DESIGN.md` / 令牌 → **直接采用并映射**，不走选项板（有则把客户规范摘要进调研纪要即可）  
- 日常 B 端按已有金样改列表/抽屉/筛选 → 只认 **frontend-ui**  
- 只要修平行皮肤、操作者文案、已定案闸 → frontend-ui  
- 只要正式 UX 评审 / 无障碍专项 → ui-skill-router → impeccable / jakubkrehel（可**引用**已有 DESIGN.md，不再选种子）  
- 仅换 UI 库版本、未要求换视觉语种 → 不触发本流程  

**硬闸**：命中「用」时，**禁止**口头丢一个品牌名就落库；须调研纪要 + HTML 选项板 + 客户明确择定后，才写生效 `DESIGN.md`。未择定不得写业务页换皮。

## 4. 怎么选种子（举例 · 非封闭）

目录会增，选时以 [仓库 README 分类](https://github.com/VoltAgent/awesome-design-md) 为准；下列只帮助「别选错气质」：

| 产品气质 | 优先翻这些类目 / 常见种子 | 慎选 |
|---|---|---|
| B 端后台 / ERP / 内部工具 | Productivity & SaaS、Developer Tools：**Retool**、**Linear**、**Notion**、**SAP**、企业向 **IBM** | 超跑/奢侈品、强海报营销页 |
| 开发者文档 / 控制台 | Backend & DevOps、Dev Tools：**Vercel**、**Stripe**（偏产品站）、**Supabase**、**GitHub** | 电商摄影大片 |
| 营销落地 / 品牌站 | 按行业翻 Design/Creative、Fintech、Media；或客户点名品牌 | 把 ERP 壳做成 Ferrari 全黑大字（可读性与密度冲突） |
| 数据密集仪表盘 | **Sentry**、**Mixpanel**、**Cohere** 等偏 dashboard 描述 | 纯编辑部留白站 |

选种原则：

1. **先产品类型，后好看**——后台密度与营销留白不可混用同一套 Do/Don't。  
2. **只定一份**——项目根只认一个生效 `DESIGN.md`；禁止多份品牌并行。  
3. **选项板只放 3～4 份**——禁止一次甩整目录；候选须能对照调研纪要的气质/忌讳。  
4. **UI 库另选**——awesome 管「长什么样」；Element Plus / TinyVue / TDesign 仍走访谈 E5（`frontend.ui`），令牌映射到库主题变量，而不是换栈。  
5. **版权与预期**：语料来自公开站点 CSS 提炼，用于 Agent 一致性生成；**不宣称**拥有该品牌商标权；对外商用若需「长得像某品牌」须客户自担合规。

## 5. 调研 → 可视化选项 → 择定（硬流程）

模板：

| 产物 | 路径（固定） | 模板 |
|---|---|---|
| 调研纪要 | `docs/前端风格调研.md` | [templates/前端风格调研.md](templates/前端风格调研.md) |
| HTML 选项板 | `docs/前端风格选项板.html` | [templates/style-options-board.html](templates/style-options-board.html) |
| 生效种子 | 项目根 `DESIGN.md`（或 AGENT 登记唯一路径） | 上游 awesome 对应品牌 md |

### 5.1 调研（与客户对口径）

短纪要即可，**禁止**空话堆砌。至少落：

1. 产品类型（B 端后台 / 营销站 / 仪表盘…）与主读者  
2. 有无 VI / Figma / 旧系统截图气质（有则摘要色与密度；生产旧系统只读、零写入）  
3. 密度偏好（紧凑列表 vs 留白）、明暗偏好、忌讳（如禁紫渐变、禁全黑海报风）  
4. 参考站点或「像谁」的口头点名（可空）  
5. 触发原因：`无VI·要气质` / `重构前端视觉`

### 5.2 候选（3～4 份）

按 §4 与纪要筛候选；每份写清：品牌 slug、一句话气质、**适/慎**一句、上游 `DESIGN.md` URL。  
重构场景：可把「保持现状微调」列为选项之一（须仍可视化，不得口头默认）。

### 5.3 可视化选项板（载体固定：离线 HTML）

1. 复制 `templates/style-options-board.html` → `docs/前端风格选项板.html`。  
2. 为每个候选填：名称、气质句、色板 CSS 变量（从该品牌 DESIGN.md 摘主色/表面/边框/强调）、字体样、一屏壳示意（侧栏+顶栏+表行即可）、适/慎。  
3. 交给客户**本地浏览器打开**对照；禁止只丢 Markdown 表或纯链接冒充「已可视化」。  
4. 可选：附上游 `preview.html` 链接作补充，**不能替代**本选项板。

### 5.4 择定与落库

1. 客户明确点选（纪要写「选定：\<slug\>」+ 日期）。  
2. 将该站 `DESIGN.md` 拷到登记路径；可选保留 `preview.html` 仅供人眼对色，不进运行时依赖。  
3. 登记：  
   - `SELECTION.json` → `frontend.design_md`：`{ "source": "awesome-design-md", "brand": "<slug>", "path": "DESIGN.md", "url": "https://github.com/VoltAgent/awesome-design-md", "research": "docs/前端风格调研.md", "options_board": "docs/前端风格选项板.html" }`  
   - `agent/AGENTS-前端.md`「全局基底 / 设计令牌」：写明「视觉语种以根目录 DESIGN.md 为准；改观感先改该文件再改 tokens」。  
4. **映射令牌**：按 DESIGN.md 色板/间距写入 `styles/tokens`（或等价）；**禁止**业务页再写死另一套主色。  
5. **再路由**：若还需外部生成/评审，走 ui-skill-router；资产探测须先读到该 `DESIGN.md`，主 skill **不得**无视种子另起风格。  
6. **日常写页**：种子已定且壳已立 → 只走 frontend-ui；换种 = 改既有视觉能力，须再走本流程并征得同意。

## 6. 与 ui-skill-router 的衔接

资产探测顺序在「本地 DESIGN.md」处 assembles：

- **已有 DESIGN.md** → 记为语种约束；路由照常选 taste / ui-ux-pro-max / impeccable / jakubkrehel，但主 skill **只落地/扩展，不换语种**。  
- **无 DESIGN.md 且任务是新建/重构视觉** → **先走本专册 §5**（调研 + HTML 选项板 + 择定）；禁止 router 口头推荐一个品牌就开写。用户拒绝选种时，才允许主 skill 自建（须在结论标注【无种子·主 skill 自建】）。  
- **禁止**：把 awesome-design-md 标成「主 Skill」与四者并列驱动；它是 **Stage 0 种子**，不是 Stage 2 生成器。

## 7. 验收挂钩

- [ ] 触发条件命中（无 VI·要气质 **或** 重构前端视觉）时：存在 `docs/前端风格调研.md` 与 `docs/前端风格选项板.html`，且纪要含选定 slug  
- [ ] 选项板含 **3～4** 个可对照卡片（色板 + 字体样 + 壳示意）；非纯文字列表  
- [ ] 仓库内存在登记路径的 `DESIGN.md`，且前端 AGENT / `SELECTION.frontend.design_md` 指向一致（含 research / options_board 路径）  
- [ ] `styles/tokens`（或等价）与 DESIGN.md 色板/字体无第二套平行主色  
- [ ] 后续 ui-skill-router 路由结论写明「服从已有 DESIGN.md」或「无种子·已标注」  
- [ ] 日常改业务页未因「换个品牌试试」擅自替换生效 DESIGN.md（换种须重走 §5）

## 8. 维护

- 目录更新跟上游仓库；本 skill **不 vendoring** 百份 md（体积与授权噪音），只固定上游 URL 与分工。  
- 客户定制 VI：写自有 `DESIGN.md` 或改令牌，**不要**改 arch 专册举例表冒充上游。  
- 选项板与调研纪要属选型/重构产物，**不进**运行包依赖；可留在 `docs/` 备查。  
- 发现与 frontend-ui / router 条款冲突：以「项目已定 Harness > 已落地 DESIGN.md > 外部 skill」仲裁，并回写本专册分工表。
