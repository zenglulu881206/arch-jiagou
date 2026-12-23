# UI Skill 选择路由（前端）

> **正文唯一入口**：[companion/ui-skill-router/SKILL.md](companion/ui-skill-router/SKILL.md)  
> 禁止在本文件与 companion 之间长期双源抄全文。

## 与 `frontend-ui.md` / `design-md-seed` 防打架（先读这段）

| | **[design-md-seed.md](design-md-seed.md)** | **[frontend-ui.md](frontend-ui.md)** | **本路由** |
|---|---|---|---|
| **一句话** | 从 [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) **选定**视觉语种 `DESIGN.md` | 项目**已经定死**的壳/令牌/控件纪律（Harness） | **要不要、选哪个**外部 UI skill（生成/评审/质检） |
| **典型触发** | 无 VI·要气质或重构前端视觉（调研→HTML 选项板→择定） | 写前端 AGENT、业务页对齐金样、改 `styles/` / commons | 落地页质感、设计系统生成、UX 评审、无障碍专项 |
| **不做什么** | 不当主生成 skill、不写业务闸 | 不选 taste / impeccable 等外部 skill | 不重写项目令牌入口、不另造平行壳、不替代 `AGENTS-前端`、**不替代选种** |

**硬闸：**

1. B 端/ERP **日常实现与样式一致性** → 只走 `frontend-ui` + 项目前端 AGENT；**本路由退出**（输出「非 router 场景，交 frontend-ui」即可）。
2. 仅当任务明确属于「外部视觉生成 / 正式评审 / 专项质检」或用户点名本路由 → 才 Read companion 正文并选主 skill。
3. 规则优先级：`AGENTS-前端` / 令牌 / `frontend-ui` **>** 已落地 `DESIGN.md`（awesome 或自有） **>** 主 UI skill **>** 辅助 UI skill。
4. 禁止把「改个筛选栏间距」升级成加载 taste 或 ui-ux-pro-max。
5. **awesome-design-md 是 Stage 0 种子，不是第 5 个主 Skill**；无 `DESIGN.md` 且要新建/重构视觉时，路由结论须先指向 [design-md-seed.md](design-md-seed.md) §5（调研 + HTML 选项板 + 择定），禁止口头推荐一个品牌就开写；用户拒绝选种时标注【无种子·主 skill 自建】；禁止与 taste / ui-ux-pro-max 并行「两个都生成风格」。

## 何时读（本路由）

- 用户点名：`ui-skill-router` / UI 路由
- 营销落地页 / 品牌官网 / 去模板感视觉重做
- 明确要求用外部 skill 搭后台设计系统
- 已有界面正式 UX 评审、交付前无障碍/对比度/排版审计

读后：输出路由结论 → 再进入**一个**主 UI skill；禁止未路由并行加载 4 个。若本地尚无 `DESIGN.md` 且属新建视觉，先指向 [design-md-seed.md](design-md-seed.md)。

## 何时不读（交回 frontend-ui / 种子专册）

- 生成/补齐前端 AGENT 的 UI 三节
- 按已有令牌与 commons 写业务页
- 修平行皮肤、双端壳、操作者文案、已定案 UI 闸
- 仅选/换品牌 `DESIGN.md` 种子 → [design-md-seed.md](design-md-seed.md)
- 分页/竞态等工程横切 → [frontend-engineering.md](frontend-engineering.md)

## 安装

```bash
bash <arch-jiagou>/scaffold/install-companion-skills.sh --with-recommended
python3 <arch-jiagou>/scaffold/check-companion-skills.py --with-recommended
```

Managed skills（`taste-skill` / `ui-ux-pro-max` / `impeccable` / `jakubkrehel/skills`）按需用 `find-skills` 安装；缺则走路由降级，不得假装已执行。  
**awesome-design-md** 不装成 skill：按需打开上游仓库或 [getdesign.md](https://getdesign.md)，拷贝一份 `DESIGN.md` 即可（见 design-md-seed.md）。
