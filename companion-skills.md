# 默认伴生 Skills（马尾辫 · Grill · 调研/前端）

> **目标**：装完 `arch-jiagou` 后，主流调研/设计压测/极简实现/前端工程 skill **默认可用**，不靠「本机碰巧链过」。  
> **本 skill 不替代**伴生 skill 正文；日常执行仍读各 skill 自己的 `SKILL.md`。

## 1. 为何要伴生

| 场景 | 只靠 arch-jiagou | 需要伴生 |
|---|---|---|
| 方案未压测就开写 | 有访谈题库，但缺「逐题拷问」仪式 | **grill-me / grilling** |
| 实现膨胀、同构再造 | 有手术刀/复用条款 | **ponytail（马尾辫）** 把 YAGNI 拉满 |
| 找第三方 skill | 无发现面 | **find-skills** |
| 模块边界/加深设计 | 有 scaffold 分层 | **codebase-design** / **domain-modeling** |
| React/组合式前端性能 | 本 skill 默认 Vue 金样，跨栈前端仍要主流实践 | **vercel-react-best-practices** 等 |
| 外部 UI skill 编排（落地页/评审/质检） | `frontend-ui` 只管项目壳令牌，不选 taste 等 | **ui-skill-router**；日常写页不触发 |
| 无 VI·要气质或重构前端视觉 | frontend-ui 不管品牌目录；taste 不宜凭空造语种 | **awesome-design-md**：调研 + HTML 选项板 → 择定 `DESIGN.md`（[design-md-seed.md](design-md-seed.md) §5；Stage 0，非主 Skill） |
| 编码行为底线 | 继承准则已含 Karpathy 精神 | **karpathy-guidelines** 作可点名 skill |

## 2. 默认必装包（Required）

| 技能名 | 别名/触发 | 来源安装 | 真实场景何时用 |
|---|---|---|---|
| **ponytail** | 马尾辫、be lazy、yagni、最短路径 | 本仓库 `companion/ponytail/`（registry 无此包） | 写/改/审代码时强制极简；与 arch 手术刀叠加 |
| **grill-me** | grillme、grill me | `skills add mattpocock/skills@grill-me -g -y` | 方案/设计压测；入口薄封装 |
| **grilling** | /grilling | `skills add mattpocock/skills@grilling -g -y` | 与 grill-me 成对；真正访谈正文 |
| **find-skills** | 有没有 skill、find a skill | `skills add vercel-labs/skills@find-skills -g -y` | 发现/安装其它 skill |
| **karpathy-guidelines** | karpathy | `skills add multica-ai/andrej-karpathy-skills@karpathy-guidelines -g -y` | 编码行为；与继承准则同精神 |
| **codebase-design** | deep modules、seam | `skills add mattpocock/skills@codebase-design -g -y` | 模块接口/加深设计 |
| **arch-jiagou** | 架构选型、Harness | 本仓库 | 选型/脚手架/约束工程 |

安装后须在**当前 Agent 能读到的 skills 根**出现可解析的 `SKILL.md`（见 §4）。

## 3. 默认推荐包（Recommended · 按场景）

| 技能名 | 场景 | 来源 |
|---|---|---|
| **grill-with-docs** | 压测同时落 ADR/术语表 | `mattpocock/skills@grill-with-docs` |
| **domain-modeling** | 领域语言 / ADR | `mattpocock/skills@domain-modeling` |
| **diagnosing-bugs** | 疑难 bug / 性能回归 | `mattpocock/skills@diagnosing-bugs` |
| **prototype** | 多方案 UI 原型对比 | `mattpocock/skills@prototype` |
| **vercel-react-best-practices** | React/Next 性能与写法 | `vercel-labs/agent-skills@vercel-react-best-practices` |
| **vercel-composition-patterns** | 组件组合 API、布尔 prop 膨胀 | `vercel-labs/agent-skills@vercel-composition-patterns` |
| **ui-skill-router** | 前端 UI/UX 任务选主 skill 与流水线 | 本仓库 `companion/ui-skill-router/`（见 [ui-skill-router.md](ui-skill-router.md)） |
| **awesome-design-md** | 无 VI·要气质或重构前端：调研+选项板后选 `DESIGN.md`（Stage 0） | 上游 [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)；**不**装成 skill，见 [design-md-seed.md](design-md-seed.md) |
| **code-editing** | Codex/多 Agent 改码路径声明 | 作者 Codex 技能树（按环境） |

Vue 为主的项目仍建议装 Vercel React 两包作**跨栈参考**，不强制改栈；写 Vue / B 端页时优先本 skill 的 `frontend-ui.md` / `frontend-engineering.md`，**不要**为此打开 ui-skill-router。  
仅落地页质感、外部设计系统、正式 UX 评审、无障碍专项（或用户点名）时触发 `ui-skill-router`，再进入其选定的 managed skill；缺包则 `find-skills` 或按路由降级。  
无客户 VI·要气质，或用户要求重构前端视觉时：先按 design-md-seed §5 做调研 + HTML 选项板，客户择定后再拷 `DESIGN.md`，再交给 router / frontend-ui；**禁止**口头点名落库；**禁止**把 awesome 与 taste / ui-ux-pro-max 当成同类主 Skill 并行。

## 4. 真实可用判定（硬）

「列出过」≠「可用」。下列**全部**满足才算装好：

1. **文件在**：`SKILL.md` 存在且可读（非断链）。  
2. **Agent 根可见**：至少落在下列之一（或 `skills list -g` 显示且 Agents 含当前工具）：  
   - `~/.agents/skills/<name>/SKILL.md`  
   - `~/.claude/skills/<name>/SKILL.md`  
   - `~/.codex/skills/<name>/SKILL.md`  
   - Cursor 用户技能目录下同名  
3. **触发可念**：用户说「马尾辫 / grillme / 帮我 grill 这个方案」时，Agent 应**先 Read 对应 SKILL.md 再执行**，禁止只口头答应。  
4. **与 arch 分工不打架**：grill 管方案拷问；ponytail 管实现极简；arch-jiagou 管选型与 Harness。禁止用 ponytail 跳过容灾/双闸等硬约束。

自检：

```bash
python3 <arch-jiagou>/scaffold/check-companion-skills.py
# 缺则：
bash <arch-jiagou>/scaffold/install-companion-skills.sh
# 或 --with-recommended
```

## 5. 写入 harness / 选型

生成或逆向项目时：

1. `SELECTION.json` → `engineering.skills.required` **必须**含上表必装名 + `trigger` + `availability`（`installed` / `missing` 以本机 check 为准）。  
2. 根或研发流程 AGENT 增加一节「默认伴生 skills」：点名触发句 + 指针本专册。  
3. 约束登记表「Agent、技能与研发工作流」域：验证方式含 `check-companion-skills.py`。  
4. **禁止**把伴生 skill 全文抄进项目 AGENT；只登记名称、触发、验证命令。

## 6. 安装纪律

1. 优先官方 `skills` CLI（`-g -y`，按需 `-a` 指定 Agent）。  
2. ponytail / ui-skill-router 无 registry 包：由 `install-companion-skills.sh` 从本仓库 `companion/<name>` **链到** `~/.agents/skills/<name>`（并尽量链到 Claude/Codex）；推荐包需加 `--with-recommended`。  
3. 修断链：若 `~/.claude/skills/grill-me` 指向不存在的路径，安装脚本须重建。  
4. 国内网络：`skills add` 走 GitHub；失败则提示手动 clone 到 `~/.agents/repos/` 再链。  
5. 不把第三方 skill 私钥或客户项目路径写进本专册。

## 7. 验收清单

- [ ] `check-companion-skills.py` 退出码 0（必装项全绿）  
- [ ] `skills list -g` 能看到 ponytail / grill-me / grilling / find-skills 等  
- [ ] 新开对话：用户说「用马尾辫改这段」→ Agent 读取 ponytail `SKILL.md`  
- [ ] 用户说「grillme 压测这个方案」→ 进入逐题拷问，一次一问  
- [ ] 与 arch-jiagou 同会话：选型仍走 arch；压测走 grill；实现极简走 ponytail  
- [ ] 用户说「做个落地页 / 正式评审这个页 / 无障碍走查」→ 先读 `ui-skill-router` 再进选定 UI skill  
- [ ] 用户说「按金样改销售订单抽屉 / 补 AGENTS-前端 UI 表」→ **只**走 `frontend-ui`，不加载 ui-skill-router  
- [ ] 用户说「视觉想像 Linear / 从 awesome-design-md 选种子 / 重构前端视觉」→ 先读 `design-md-seed` §5：调研纪要 + HTML 选项板 → 择定后落入 `DESIGN.md`；不把 awesome 当主生成 skill  

