# arch-jiagou · 架构选型落地与 Agent 约束方法

把「怎么做架构选型」固化成 AI Agent 能照着执行、能被脚本检查的一套方法。支持 Agent Skills 的客户端共用 [SKILL.md](SKILL.md)。可直接点名 `arch-jiagou`，支持自动匹配的客户端也可根据任务描述选择它。

从 [SKILL.md](SKILL.md) 进入。局部改造、只读评审、迁移核对可单独使用。比如“用 arch-jiagou 评审付款断网后重试，只给验证方案”，只核对原请求、流水、撤权与并发，不启动脚手架。

[完整架构交付](architecture-steps.md)包含以下产物，并附填写后的[标准验收清单](templates/标准验收清单.xlsx)。

| 产物 | 内容 | 落点 |
|---|---|---|
| 选型表 | 13 个决策轴，每轴写选定、否决、代价 | `SELECTION.md` + `SELECTION.json` |
| 标准架构图 | 上下文、容器、后端分层、前端外壳、数据域、权限、授权、部署、业务主链共 9 幅 Mermaid，索引里标明每幅的状态 | `docs/架构图/` |
| Agent 约束（Harness） | 根 `AGENTS.md`（按需加载）+ 分层 AGENT；含行为铁律、样式基底、项目内流程全文（有长链时） | `AGENTS.md`、`agent/` |
| 项目特化入口 | 词表、角色细表、脚本清单，与架构约束隔离 | `docs/项目特化/` |
| 踩坑与结晶 | QA 手册 + 已定案 UI 闸 + 表头固定闸 + 定稿锁硬闸；同类坑升格硬约束 | `docs/QA手册/`、`admin/scripts/check-agreed-ui-defaults.py`、`admin/scripts/check-picker-header-pin.py`、`admin/sealed/` + `check-sealed-locks.py` |
| 反馈沉淀与回流 | 需求纠偏、验收返工、用户反馈、事故和可复用技术/Agent 规则的结构化记录、检查与跨项目候选登记 | `log/反馈沉淀/`、`learning-loop.md`、`docs/技能改进登记.md` |
| 代码脚手架 | 官方 init 基线 + 经验增量，生成后用浏览器真实验收 | `vue/`、`server/` 等 |

## 流程

1. **访谈**：按 [interview.md](interview.md) 先问分岔题（部署在客户侧还是云、Go 还是 Python、轻后端还是标准分离、数据量、授权、AI 接入、目标系统版本……），用联动规则预填默认值，每轮不超过 5 题。
2. **定原型**：从 6 个原型里选一个（[archetypes.md](archetypes.md)），没有匹配的就列差分、命名新原型。
3. **填选型表** → **出架构图** → **生成分层 AGENT**（模板在 [templates/](templates/)）。
4. **生成脚手架并验收**：`scaffold/init.py` 生成，`scaffold/verify.py` 验收。
5. **机器自检与交付验收**。运行 `scaffold/check-harness.py --render`，再复制[标准验收清单](templates/标准验收清单.xlsx)到目标项目，核对交付范围、文件与运行证据，提交逐项结论。功能增量与生产上线继续使用这份清单。

## 原型与脚手架支持

| 原型 | 典型场景 | 技术栈 | init 支持 |
|---|---|---|---|
| `erp-go-vue-pg` | 客户内网 ERP，多岗位单据链 | Vue 3 + Element Plus；GoFrame；PostgreSQL | 支持 |
| `intranet-go-exe` | 客户 Windows 内网（含 Win7），单 exe 交付 | Vue 3；Go 1.20 + GoFrame v2.7（后端托管前端）；SQLite / PG | 支持（Win7 实机待验证） |
| `ai-go-python-sidecar` | 客户侧，AI 能力依赖 Python 生态 | Go 主后端 + FastAPI 侧车 | 支持 |
| `light-python-sqlite` | 单人自用，业务规则少 | Python 标准库 + SQLite + 单 HTML | 支持 |
| `ai-python-instance` | AI 问答，一客户一实例 | FastAPI + Redis + Docker | 只出文档 |
| `saas-bff-pg` | 云端多租户 | Go 或 Node BFF + PG | 只出文档 |

脚手架 = **官方 init**（create-vue、gf init、python -m venv）+ **经验增量**（overlay）。基线随官方升级，skill 只沉淀增量，例如：

- 前端：`layouts/` 唯一外壳、`views/<模块>/<功能>/index.vue`、`api/request.ts` 唯一请求入口、`components/common/` 统一样式组件、`utils/` 纯函数、`styles/` 设计令牌。
- 后端：`api/<业务>/v1/<业务>.go` 一个业务一个文件；controller 一行转调；`logic/<业务>/<场景>.go` 一个场景一个文件，测试放同目录；不设 service 层。

每个增量的明细（基线表 / 增量表 / 删改表）见 `scaffold/*.md`。

## 安装与更新（分发给他人时必读）

**必须用 git clone**，才能跟着 GitHub `main` 自动对齐；zip 解压无法更新。

```bash
git clone https://github.com/zenglulu881206/arch-jiagou.git ~/.agents/skills/arch-jiagou

# 对齐官方（fetch + 落后则 fast-forward）
python3 ~/.agents/skills/arch-jiagou/scaffold/update-skill.py

# 只检查是否落后（退出码 2 = 落后）
python3 ~/.agents/skills/arch-jiagou/scaffold/update-skill.py --check
```

普通任务使用当前版本。仅在维护时按 [安装与更新](docs/安装与更新.md) 检查并按授权更新。
注意：更新的是 **skill 仓库**，不会自动改写已生成业务项目里的 AGENTS。

## 快速开始

环境：Node 22.18+、Go 1.25+ 与 GoFrame CLI（gf）、Python 3.11+、本机 Chrome、Python Playwright。依赖默认走国内镜像（npmmirror、goproxy.cn、清华 PyPI）。

```bash
S=~/.agents/skills/arch-jiagou        # 本仓库克隆到这里
T=/tmp/demo-project                            # 先在沙箱目录试

python3 $S/scaffold/init.py   --selection $S/examples/dry-run-acme-quote/SELECTION.json --target $T
python3 $S/scaffold/verify.py --selection $S/examples/dry-run-acme-quote/SELECTION.json --target $T
```

`verify.py` 会做这些：前端类型检查与构建；`go vet`、`go test`、`go build`；起服务查健康检查；打开有头浏览器走正例和反例。约定端口被占用时直接失败，不会换端口另起一份。完整演练见 [examples/dry-run-acme-quote/](examples/dry-run-acme-quote/)。

## 目录

| 路径 | 内容 |
|---|---|
| `SKILL.md` | 按目标、权限与风险选取工作范围 |
| `architecture-steps.md` | 架构交付步骤与自检清单 |
| `learning-loop.md` | 需求纠偏、验收与事故反馈、可复用技术和 Agent 经验的分流、验证与回流流程 |
| `docs/技能改进登记.md` | 脱敏的跨项目技能改进候选、证据层级、待验证条件和处理状态 |
| [企业业务指南](enterprise-delivery.md) | 数据建模、权限、审批、结算、界面契约、迁移与验证，配套[业务验收表](templates/企业业务验收.md)和[列核对 SQL](templates/entity-column-check.sql) |
| [若依架构本质](ruoyi-essence.md) | 企业后台默认参考的分层、身份、权限、安全与系统管理机制；借本质，不抄界面与技术栈 |
| `interview.md` | 选型访谈题库（分岔题、联动规则、原型映射、SELECTION.json 字段） |
| `axes.md` / `archetypes.md` | 13 个决策轴 / 6 个原型 |
| `diagrams/` | 9 幅标准架构图模板与质量闸门 |
| `templates/` | 分层 AGENT 模板 |
| `global-agents.md` + `templates/AGENTS.inherited.md` | **完整继承**§2/§3/§4（GitHub 用户不依赖作者 `~/AGENTS.md`） |
| `scaffold/` | 脚手架说明、overlay 增量、`init.py` / `verify.py` / `check-harness.py` / `check-feedback-record.py` / **`update-skill.py`** |
| `docs/安装与更新.md` | 分发契约、clone 安装、对齐 GitHub、可选定时任务 |
| 其余 `*.md` | 专册：流程族、**能力装配**（业务开闭三分 Tab）、模块金样、双说明书、数据保护、**若依架构本质**、**数据容灾**、**部署运维**（节点管理 · 上传进度）、**伴生 skills**、前后端工程横切、Web Push、手机 PDF、钉钉、**对象存储读图缓存**、测试验收、踩坑、活文档等 |
| `companion/ponytail/` | 马尾辫（ponytail）随仓分发；`install-companion-skills.sh` 链到各 Agent |
| `scaffold/install-companion-skills.sh` / `check-companion-skills.py` | 默认安装/自检 grillme、马尾辫、find-skills 等 |
| `examples/` | 绿场演练（acme-quote）与样板 ERP 金样说明 |

## 来源

企业系统部分参考 [enterprise-admin-system 的固定版本](https://github.com/ma417045834/enterprise-admin-system/tree/5ef9a2a07777b27c86ec202127b2854553709e1a)，按本仓的选型轴、分层 AGENT 和验收流程重新编写。运行时不依赖上游仓库。

企业后台的身份、权限、安全与系统管理默认对照若依（RuoYi / RuoYi-Vue / 必要时 RuoYi-Cloud）已经跑通的机制，见 [ruoyi-essence.md](ruoyi-essence.md)。只借分层、授权、数据范围、会话失效和审计，不搬其界面、表名或默认 Java 技术栈。

方法和默认值来自作者的多个真实项目：ERP、单人办公项目、AI 审核（Go + Python AI 侧车）、AI 问答（一客户一实例）、授权签发后台、Win7 内网单 exe 交付。所有清单都是**举例而非穷举**，遇到新场景按同样格式增补。
