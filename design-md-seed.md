# DESIGN.md 视觉语种种子（awesome-design-md）

> **资产来源**：[VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)（MIT；百余份从真实站点提炼的 `DESIGN.md`）  
> **本专册只管**：何时选种子、怎么落入项目、与现有前端栈如何**分工不重叠**。  
> **不管**：项目壳/令牌硬闸（[frontend-ui.md](frontend-ui.md)）、外部 skill 主驱动编排（[ui-skill-router.md](ui-skill-router.md)）。

## 1. 一句话定位

| | 是什么 | 不是什么 |
|---|---|---|
| **awesome-design-md** | **可复制的视觉语种目录**：色板、字体阶梯、组件态、布局与 Do/Don't 写成 Agent 可读的 `DESIGN.md` | 不是可执行 skill、不是项目 Harness、不是评审/无障碍工具、不替代 Element Plus 等 UI 库选型 |

用法（官方同构）：从目录里挑一份 → 拷入项目根（或登记路径）`DESIGN.md` → 告诉 Agent「按本文件生成/对齐界面」。

## 2. 与现有前端栈分工（硬 · 防重复）

按**最擅长的一层**各管一段；禁止把 awesome 当第 5 个「主生成 skill」与 taste / ui-ux-pro-max 并行抢风格。

| 层 | 谁 | 最擅长 | 输入 | 产出 | 禁止越界 |
|---|---|---|---|---|---|
| **0 语种种子** | **awesome-design-md** | 真实品牌视觉深度：氛围、语义色、字体、组件态、响应式、反模式 | 产品类型 + 气质偏好 | 项目内一份 `DESIGN.md`（+ 可选 preview） | 不写业务壳/commons、不跑 UX 评审、不发明项目闸门 |
| **1 项目硬约束** | **frontend-ui** + `AGENTS-前端` | B 端壳、令牌唯一入口、弹窗三类、双端、操作者文案、已定案 UI 闸 | 已定种子或 UI 库默认 | Harness + `styles/tokens` / commons | 不从零「创作品牌海报感」；不代替选外部 skill |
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

**用（升格为选型一步）：**

- 绿场或大改视觉，客户**没有**自有 VI/Figma，但希望「像 Linear / Stripe / Retool / Notion…」而不是 AI 默认紫渐变  
- 营销站、产品官网、对外落地页要明确品牌气质  
- 明确要求「先定 DESIGN.md 再写页」，或点名 awesome-design-md / getdesign.md  

**不用（交给别层）：**

- 日常 B 端按已有金样改列表/抽屉/筛选 → 只认 **frontend-ui**  
- 客户已给 VI / 现成 `DESIGN.md` / 令牌 → **直接采用**，不必再从 awesome 挑一份盖掉  
- 只要修平行皮肤、操作者文案、已定案闸 → frontend-ui  
- 只要正式 UX 评审 / 无障碍专项 → ui-skill-router → impeccable / jakubkrehel（可**引用**已有 DESIGN.md，不再选种子）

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
3. **UI 库另选**——awesome 管「长什么样」；Element Plus / TinyVue / TDesign 仍走访谈 E5（`frontend.ui`），令牌映射到库主题变量，而不是换栈。  
4. **版权与预期**：语料来自公开站点 CSS 提炼，用于 Agent 一致性生成；**不宣称**拥有该品牌商标权；对外商用若需「长得像某品牌」须客户自担合规。

## 5. 落入项目的步骤（选型 / 绿场）

1. **访谈**：轴 3 样式——无客户 VI 时问是否采用 awesome 种子；有则记品牌名与 URL。  
2. **落文件**：将选定站点的 `DESIGN.md` 拷到项目根（或 `docs/DESIGN.md`，须在前端 AGENT 写明唯一路径）。可选保留 `preview.html` 仅供人眼对色，不进运行时依赖。  
3. **登记**：  
   - `SELECTION.json` → `frontend.design_md`：`{ "source": "awesome-design-md", "brand": "<slug>", "path": "DESIGN.md", "url": "https://github.com/VoltAgent/awesome-design-md" }`  
   - `agent/AGENTS-前端.md`「全局基底 / 设计令牌」：写明「视觉语种以根目录 DESIGN.md 为准；改观感先改该文件再改 tokens」。  
4. **映射令牌**：按 DESIGN.md 色板/间距写入 `styles/tokens`（或等价）；**禁止**业务页再写死另一套主色。  
5. **再路由**：若还需外部生成/评审，走 ui-skill-router；资产探测须先读到该 `DESIGN.md`，主 skill **不得**无视种子另起风格。  
6. **日常写页**：种子已定且壳已立 → 只走 frontend-ui，不再打开 awesome 目录「再挑一个」。

## 6. 与 ui-skill-router 的衔接

资产探测顺序在「本地 DESIGN.md」处 assembles：

- **已有 DESIGN.md** → 记为语种约束；路由照常选 taste / ui-ux-pro-max / impeccable / jakubkrehel，但主 skill **只落地/扩展，不换语种**。  
- **无 DESIGN.md 且任务是新建营销/后台视觉** → 路由结论中**先建议**从 awesome 选种子（一轮澄清：产品类型 + 气质），再进主 skill；用户拒绝选种时，才允许主 skill 自建（须在结论标注【无种子·主 skill 自建】）。  
- **禁止**：把 awesome-design-md 标成「主 Skill」与四者并列驱动；它是 **Stage 0 种子**，不是 Stage 2 生成器。

## 7. 验收挂钩

- [ ] 若选型声明使用种子：仓库内存在登记路径的 `DESIGN.md`，且前端 AGENT / SELECTION 指向一致  
- [ ] `styles/tokens`（或等价）与 DESIGN.md 色板/字体无第二套平行主色  
- [ ] 后续 ui-skill-router 路由结论写明「服从已有 DESIGN.md」或「无种子·已标注」  
- [ ] 日常改业务页未因「换个品牌试试」擅自替换生效 DESIGN.md（换种 = 改既有视觉能力，须征得同意）

## 8. 维护

- 目录更新跟上游仓库；本 skill **不 vendoring** 百份 md（体积与授权噪音），只固定上游 URL 与分工。  
- 客户定制 VI：写自有 `DESIGN.md` 或改令牌，**不要**改 arch 专册举例表冒充上游。  
- 发现与 frontend-ui / router 条款冲突：以「项目已定 Harness > 已落地 DESIGN.md > 外部 skill」仲裁，并回写本专册分工表。
