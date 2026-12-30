# 选型访谈题库

> 题目和默认值来自 6 个真实项目：样板 ERP（客户内网，Go+PG）、单人办公项目（云，Python 轻后端+SQLite）、AI 审核项目（客户内网，Go 主 + Python AI 侧车）、AI 问答项目（一客户一实例，Python+Redis）、授权签发后台（云，Go）、Win7 内网项目（客户 Windows 7 内网，Go 单 exe）。
> 题目**举例非穷举**：遇到新场景按同样格式增补，并注明出处项目。

## 0. 用法

1. **先问分岔题，后问细节题**：按 A → N 顺序。A–I 节会改原型或技术栈，必须先定；J–N 在原型定了之后再问。
2. **预填默认值**：先按第 2 节的联动规则推出默认值，整张表预填好，只问「何时必问」命中的题，每轮 ≤5 题。用户说「按默认」可取其余题的默认；**A1 称呼除外——始终必问，禁止用全局规则或举例称呼冒充实填**。
3. **一题一判定**：每题的答案都要落到「影响」列写的产物上：选型表某轴、`SELECTION.json` 某键、某份 AGENT、某幅图。答案不影响任何产物的题，删掉不问。
4. **双写**：答案同时写进 `SELECTION.md`（13 轴：选定 / 否决 / 代价，以及工程工具、skills、工作流）和 `SELECTION.json`（第 3 节字段）。
5. **惯例不问**：与金样同构的决策（闸门、回写、幂等下推、弹窗三类、公共组件复用、跨域按金样复刻、函数复用与同源唯一源、多人后台的身份底座机制等）不进访谈，直接按默认定案。**不适用于 A1，以及尚无项目依据的岗位授权、自动审批和资金口径。**

## 1. 题库

### A. 身份与协作

| # | 题 | 选项 / 默认 | 何时必问 | 判定与影响 | 键 |
|---|---|---|---|---|---|
| A1 | 项目里 agent 怎么称呼你（客户实填）？ | **无默认**；以客户当场实填为准。「鲁大师」等只是举例，禁止未经询问写进选型 | **始终** | 写进根 AGENTS「顾问立场」与继承准则 `{{USER_ADDRESS}}`；尊重实填，禁止用作者习惯/全局规则/举例称呼顶替 | `identity.address` |
| A2 | 沟通和界面用什么语言？ | 简体中文 | 有海外用户时 | 根 AGENTS「交流语言」；界面 i18n 要不要做 | `identity.language` |
| A3 | 项目属于什么领域，agent 应以什么专家身份判断？ | 按 B 节推断（ERP 业务、行业合规、信息化…） | 始终 | 根 AGENTS 顾问立场的领域角色 | `identity.expert_roles` |
| A4 | 界面读者是谁，是不是非技术人员？有哪些必须用的行业词、禁用的技术词？ | 业务操作者，非技术人员 | 始终 | 前端 AGENT 文案约定；单人办公项目的教训是界面禁止出现「SQLite / API / 缓存」等词 | `identity.audience` |
| A5 | 有哪些模型可用于多 agent 协作（执行 / 审查 / 测试）？ | 按全局规则 | 要走完整多 agent 时 | 研发流程 AGENT「模型与协作」 | — |

### B. 部署位置（第一个分岔）

| # | 题 | 选项 / 默认 | 何时必问 | 判定与影响 | 键 |
|---|---|---|---|---|---|
| B1 | 部署在客户侧（客户内网 / 客户机器），还是我方或云服务器？ | 客户侧 / 云服务器 / 本机自用 | 始终 | 决定 C 节语言默认值、G 节是否授权、J 节部署方式 | `deploy.site` |
| B2 | 一个客户一套实例，还是多个客户共用一套（多租户）？ | 客户侧默认一客一套；云端要问 | 云服务器时 | 多租户要在数据层加租户键；AI 问答项目是一客户一实例 + 独立域名 | `deploy.tenancy` |
| B3 | 目标机器能不能上外网？ | 客户侧默认不能 | 客户侧时 | 离线就要整包交付依赖、模型和镜像；在线 AI 能不能用 | `deploy.network` |
| B4 | 需要分开发 / 演示 / 生产三套环境吗？ | 需要 | 有演示环境时 | AI 审核项目用三环境表区分强约束：生产去 sourcemap、日志脱敏、密钥不硬编码 | `deploy.envs` |

### C. 后端语言（Go 还是 Python）

| # | 题 | 选项 / 默认 | 何时必问 | 判定与影响 | 键 |
|---|---|---|---|---|---|
| C1 | 有多少用户？同时在线和并发写入大概多少？ | 单人 / 10–50 人 / 百人以上 | 云服务器时必问；客户侧也要问（会影响 F 节选库） | 多用户、高并发时选 Go；单人或低并发时 Python 也可以 | `scale.users`、`scale.concurrency` |
| C2 | 交付后要防止源代码泄漏吗？ | 客户侧默认要；我方服务器默认不要 | 云服务器时 | 要防泄漏就首选 Go（编译成二进制，`-trimpath -ldflags "-s -w"`）。Python 只能编译自研代码（Cython 编成 .so/.pyd，或只发 .pyc），而且需要专门的构建机：AI 审核项目用 Nuitka 编译 7GB 依赖时在 8GB 机器上内存溢出，Windows 的 .pyd 还要单独的 Windows 构建机 | `code_protection` |
| C3 | 核心能力是否依赖 Python 生态（RAG、向量库、OCR、文档解析、数据分析）？ | 否 | H 节选了 AI，或有重数据处理时 | 依赖就做成「Go 主后端 + Python 侧车服务」（AI 审核项目：由 Go 启动时拉起 FastAPI 服务），业务主链仍在 Go；纯 AI 问答类产品可以整体用 Python（AI 问答项目） | `backend.sidecar` |
| C4 | 团队维护者熟悉哪门语言？已有可复用的代码在哪门语言里？ | 跟随已有项目 | 有已有代码时 | 复用优先：授权签发后台和 Win7 内网项目共用一套 GoFrame 骨架 | — |

**默认规则**：客户侧首选 Go。云服务器时，只要 C1 是多用户或高并发、C2 要防泄漏，二者中任一项成立就选 Go；否则在 Python 和 Go 之间按 C3、C4 定。

### D. 架构形态

| # | 题 | 选项 / 默认 | 何时必问 | 判定与影响 | 键 |
|---|---|---|---|---|---|
| D1 | 轻后端还是前后端标准分离？ | 标准分离 | 单人或个人自用、业务规则少时 | **轻后端**：后端只做存取（如 单人办公项目用 Python 标准库加 SQLite 存键值，业务逻辑全在前端单页），零依赖、上手快，代价是多人同时编辑会互相覆盖，权限做不了后端强制。**标准分离**：规则、权限、计算都在后端（样板 ERP） | `shape` |
| D2 | 前端怎么交付：nginx 托管、后端进程直接托管、还是单个 HTML 文件？ | 有 nginx 用 nginx；客户 Windows 内网用后端托管 | J 节不用 nginx 时 | Win7 内网项目用 Go 进程托管前端（`SetServerRoot`），一个 exe 加资源目录就能交付；单人办公项目是单 HTML 文件，必须通过网址同源访问，双击 `file://` 打开时连不上接口 | `deploy.shape` |
| D3 | 前端需要构建流程（Vue + Vite）吗？ | 需要 | 轻后端时 | 不用构建会省事，代价是单文件越写越长、多份副本要手工同步（单人办公项目有两份 HTML 要保持一致） | `frontend.build` |

### E. 终端

| # | 题 | 选项 / 默认 | 何时必问 | 判定与影响 | 键 |
|---|---|---|---|---|---|
| E1 | 只用 PC、只用手机，还是 PC 和手机都用？ | PC + 手机 | 始终 | 决定前端 AGENT「PC/手机」表，以及布局壳是否要做窄屏 | `clients.pc`、`clients.mobile` |
| E2 | 手机端用什么形式：浏览器 H5、添加到主屏幕（PWA）、App 壳、小程序？ | H5 | E1 含手机时 | 要系统通知栏推送就走 PWA 或 App 壳（样板 ERP 两种都做了，见 web-push-pwa.md）；只是「添加到主屏幕」的话，加几个 meta 标签就够（单人办公项目） | `clients.mobile` |
| E3 | 手机上要扫码、拍照、定位吗？ | 否 | 有现场作业（仓库、巡检）时 | 扫码和拍照要 HTTPS，或者用 App 壳 | `clients.device` |
| E4 | 客户用的浏览器最低是什么版本？ | 近两年的 Chrome / Edge | 客户是老 Windows 时 | Win7 上 Chrome 最高只到 109，要核对 Vite 构建目标和 UI 库的浏览器下限 | `clients.browser_min` |
| E5 | 有没有指定 UI 规范（如华为 OpenTiny、TDesign）？ | Element Plus | 客户或已有项目指定时 | AI 审核项目、AI 问答项目、授权签发后台用 TinyVue，Win7 内网项目用 TDesign，样板 ERP 用 Element Plus；换 UI 库，前端 overlay 要跟着换 | `frontend.ui` |

### F. 数据

| # | 题 | 选项 / 默认 | 何时必问 | 判定与影响 | 键 |
|---|---|---|---|---|---|
| F1 | 数据量多大，会不会稳定增长？是企业应用还是个人自用？ | 企业、持续增长 | 始终 | 数据量大、企业应用、稳定增长时选 PostgreSQL；数据量小、个人自用时选 SQLite | `database.engine` |
| F2 | 会不会有多人同时写同一批数据？ | 跟 C1 | 想选 SQLite 时 | SQLite 同一时刻只能一个连接写；多人并发写就算数据量小也选 PostgreSQL。单人办公项目是单人使用，所以 SQLite 够用 | `database.engine` |
| F3 | 要对接客户已有的数据库吗（客户业务系统、旧 ERP）？是只读还是要写回？对方是什么库？ | 否 | 替换旧系统或对接客户既有系统时 | Win7 内网项目有两种取数方式：厂商提供视图，或者厂商推送 JSON；客户库可能是 Oracle 或 PG，要另装驱动；连接串必须加密存放 | `integration.customer_db` |
| F4 | 有旧数据要迁入吗？有没有现成的样表？ | 否 | 始终 | 迁入要按旧表原样承接、整行保留不丢列（单人办公项目）；有旧系统时按只读四段调研（research-survey.md） | `data.legacy` |
| F5 | 数据要不要跨设备同步、防止丢失？谁来备份，多久备一次？有没有**另一台机**？清空/覆盖前要不要硬闸备份？ | 要；每日异地镜像 + 清空前定点包 | 始终 | 仅本机或仅 localStorage 会丢；有生产库则读 [data-disaster-recovery.md](data-disaster-recovery.md)：异地镜像库名隔离、密钥成对、失败拒清；部署脚本绝不能删数据目录 | `data.backup` / `capabilities.data_disaster_recovery` |
| F6 | 有没有向量检索、全文检索或缓存需求？ | 否 | H 节选了 RAG 时 | 向量库用 Chroma，配 BM25；会话、缓存、防重放用 Redis（AI 问答项目） | `database.extras` |
| F7 | 本地库和云端库要不要同步？ | 否 | 一客一实例且要集中管理时 | AI 问答项目：本地 SQLite 做主库，单向异步同步到云端 PG，云端挂了业务也不受影响 | `database.sync` |

### G. 授权与防泄漏

| # | 题 | 选项 / 默认 | 何时必问 | 判定与影响 | 键 |
|---|---|---|---|---|---|
| G1 | 需要系统授权吗？按机器绑定、按到期日、还是按模块？ | 客户侧要：机器码 + 到期日；云端不要 | 客户侧时 | 选型轴 11、架构图 07、admin 签发。机器码不要包含程序路径，否则目录一挪授权就失效（Win7 内网项目）；云主机和容器里读不到磁盘序列号或 machine-id，要在宿主机校验（AI 问答项目） | `license.*` |
| G2 | 授权由谁签发？私钥放在哪？ | 签发私钥只放在开发侧自留地或签发中心，运行包只带公钥 | G1 要授权时 | 授权签发后台是集中签发中心，私钥路径走环境变量；禁止像 Win7 内网项目那样把对称密钥写死在源码里 | `license.issuer` |
| G3 | 发布包要不要按客户裁剪功能模块？ | 否 | 一套代码卖多家客户时 | AI 审核项目按 9 个模块裁剪，前端、Go、Python 三端的模块 key 必须一致，不一致就拒绝启动；同时对应能力装配（轴 13） | `license.modules` |
| G4 | 部署包要不要加密，解压密码是不是单独给？ | 客户侧要 | 客户侧时 | AI 审核项目、AI 问答项目都用加密压缩包，密码单独提供 | `release.encrypt` |
| G5 | 有哪些敏感数据要加密存储、日志里要脱敏？ | 密码、密钥、连接串 | 始终 | 生产环境密钥太弱时拒绝启动（AI 审核项目对 JwtSecret 的处理） | `security.sensitive` |

### H. AI 接入

| # | 题 | 选项 / 默认 | 何时必问 | 判定与影响 | 键 |
|---|---|---|---|---|---|
| H1 | 需要接入 AI 模型或 AI 接口吗？用来做什么？ | 否 | 始终 | 选了就读 C3 判断是否加 Python 侧车 | `ai.enabled` |
| H2 | 用在线大模型、本地模型，还是两者都用？ | 有外网用在线；离线或数据敏感用本地 | H1 为是时 | 在线和本地用一个开关切换，不自动互切（AI 问答项目的 `LLM_BACKEND`）；接口按 OpenAI 兼容协议写，便于换供应商 | `ai.mode` |
| H3 | 哪些数据不能出客户网络？ | 业务明细不出网 | 客户侧加在线模型时 | AI 审核项目只把聚合指标发给在线模型改写报告 | `ai.data_egress` |
| H4 | 本地模型用哪个，跑在什么硬件上？ | Ollama + Qwen；模型从魔塔下载 | H2 含本地时 | 容器里用不了 mlx 模型，要换 GGUF；OCR 要约 10GB 可用内存；模型加载可能要 3–15 分钟，服务启动超时要放宽（AI 问答项目） | `ai.local_model` |
| H5 | 要知识库检索（RAG）、文档解析、OCR 吗？ | 否 | H1 为是时 | 向量库 Chroma + BM25 + 重排；embedding 用 bge-large-zh 并离线加载（`HF_HUB_OFFLINE=1`）；文档解析用 MinerU、PaddleOCR | `ai.rag` |
| H6 | 回答要逐字流式显示吗？ | 要，走 SSE | H1 为是时 | nginx 要关掉 SSE 路径的缓冲 | `ai.stream` |
| H7 | API 密钥放在哪、谁能改？ | 服务器配置文件，权限 0600，不进前端、不进日志 | H2 含在线时 | 运行时可改的密钥存到数据目录（AI 审核项目） | `ai.key_store` |

### I. 开发自留地

| # | 题 | 选项 / 默认 | 何时必问 | 判定与影响 | 键 |
|---|---|---|---|---|---|
| I1 | 开发侧自留地有哪些职责？（打包部署、签发私钥、数据清洗、E2E 脚本） | 始终生成 `admin/`；按职责启用子目录 | 始终 | 根级结构统一包含 `admin/` 和 `admin/AGENTS.md`；部署时默认整树排除，运行包不可依赖其中资产。纯自用项目可留空，不删除统一目录 | `admin_zone`（兼容旧字段，不再控制是否生成） |
| I2 | 旧数据清洗、预处理脚本放哪？原始文件可以改吗？ | 放在 `admin/`；原始文件只读 | F4 要迁入时 | 数据 AGENT「资产存放路径」 | — |

### J. 部署与运维

| # | 题 | 选项 / 默认 | 何时必问 | 判定与影响 | 键 |
|---|---|---|---|---|---|
| J1 | 要做一键部署脚本吗？在哪台机器上执行？ | 要；在开发机执行：问答 → 打包 → 上传 → 远程部署；按 IP 选节点，`0) 节点管理` 统一增删改，新节点先配置并确认 | 始终 | 单人办公项目、样板 ERP、授权签发后台都是这个流程；支持只更新前端、只更新后端或整包；节点规则见 [deploy-ops.md](deploy-ops.md) §8 | `deploy.one_click` |
| J2 | 目标服务器是 Linux、Windows 还是 macOS？什么发行版、什么版本？ | Ubuntu 22.04 | 始终 | 部署脚本按系统分开写（AI 审核项目有 ubuntu 和 windows 两套模板）；macOS 用 launchd | `deploy.os`、`deploy.os_version` |
| J3 | 如果是 Windows，是哪个版本？ | Windows 10 / Server 2016 及以上 | J2 为 Windows 时**必问** | **Go 1.21 起不支持 Win7/8 和 Server 2008/2012**。要支持就锁定 Go 1.20.x + GoFrame v2.7.x，并钉 x/sys v0.15.0、otel 全家 v1.21.0，用单独的 1.20 工具链交叉编译（Win7 内网项目实机组合，init.py 自动钉）。Python 3.9 起也不支持 Win7。init.py 会拦下冲突的组合 | `deploy.os_version` |
| J4 | 有域名吗？要 HTTPS 吗？ | 云服务器有域名，用 certbot 申请证书，申请失败就先用 HTTP；客户内网用 IP 加 HTTP | 云服务器，或 E3 需要摄像头时 | 第三方集成、扫码拍照、PWA 推送都要求 HTTPS | `deploy.domain`、`deploy.https` |
| J5 | 用 nginx 吗？ | Linux 用 nginx 托管静态页面并反代 `/api`，后端只监听 127.0.0.1；Windows 内网由后端进程直接托管 | 始终 | 决定 D2 和架构图 08 | `deploy.nginx` |
| J6 | 进程怎么常驻：systemd、Windows 服务、launchd，还是容器？ | Linux 用 systemd | 始终 | 不要用 nohup 常驻（授权签发后台的现状：重启后不会自动拉起）；Windows 要不要注册成服务要问客户 | `deploy.service` |
| J7 | 要用 Docker 吗？ | 否；依赖多（AI 模型、OCR）时用 Docker Compose | H 节有本地 AI，或客户要求容器时 | 镜像源走 daocloud、阿里云；本机 Clash fake-ip 会污染镜像构建（AI 审核项目） | `backend.keep_docker` |
| J8 | 升级时怎么保住现场数据和配置？怎么回滚？上传大包时过程看得见吗？ | 保留现场 config，按示例**深合并**补缺键；数据目录、license、密钥永不覆盖；**静默切换**（先落盘再短切）+ 失败拉 `*.prev`；上传刷新进度或百分比；有生产库则叠加容灾双轨 | 始终 | 架构图 08、admin AGENT；详 [deploy-ops.md](deploy-ops.md)、[data-disaster-recovery.md](data-disaster-recovery.md) | `deploy.upgrade` |
| J9 | 后端和前端用哪个端口？本机这些端口有没有被占用？ | 后端 8000、前端开发服 5173 | 本机已有其它服务时 | `verify.py` 遇到端口被占用直接失败，不换端口另起一份 | `backend.port`、`frontend.port` |

### K. 集成

| # | 题 | 选项 / 默认 | 何时必问 | 判定与影响 | 键 |
|---|---|---|---|---|---|
| K1 | 怎么登录：账号密码、钉钉 / 企业微信、单点登录？会话存在哪，停用或改密后旧登录怎么失效？ | 账号密码；令牌指向服务端会话 | 客户有统一身份系统，或已是多人系统时 | 样板 ERP 接了钉钉登录；选钉钉时读 dingtalk-corp-app.md 并问 N4；轻后端在 URL 不公开时可以先不做登录（单人办公项目），但暴露到公网前必须补。多人后台的会话、防刷、默认口令按 [ruoyi-essence.md](ruoyi-essence.md) §4 | `auth.login` |
| K2 | 要给第三方系统开放接口吗？ | 否 | 有对接方时 | AppId + HMAC 签名 + 按 scope 限定路径（授权签发后台、Win7 内网项目）；行业有标准数据协议时优先用标准，不另起私有模型（AI 审核项目、AI 问答项目） | `integration.third_party` |
| K3 | 要推送消息吗？推到哪里：站内、手机通知栏、邮件、钉钉？ | 站内消息 | 有待办、到期提醒时 | 手机通知栏见 E2 / web-push-pwa.md；钉钉工作通知见 N4 / dingtalk-corp-app.md；到期提醒可以用定时任务发邮件（授权签发后台用 gcron） | `integration.push` |
| K4 | 文件和附件存在哪：本地磁盘还是对象存储？单个文件最大多大？ | 本地磁盘 | 附件多或要长期留档时 | nginx 的 `client_max_body_size` 要和后端上限一致（单人办公项目都是 100MB）。选了私有对象存储且页面要反复读图时，接着问 N6 | `storage.files` |
| K5 | 要打印、Excel 导入导出、定时任务吗？ | 导入导出要 | 始终 | 导入模板对齐客户现有表格；打印凭证要不要归档 | `features.io` |

### L. 业务与组织（原型定了之后再问）

| 轴 | 题 | 默认 | 何时必问 |
|---|---|---|---|
| 2 业务流程 | 主业务链从哪开始到哪结束？哪些下推是自动的、哪些要手动？有长进度条吗？ | 没有主观决策就自动下推；进度现算 | 始终 |
| 3 样式 | 客户有 VI 色或现成的设计规范吗？**无 VI 且要品牌气质**，或**用户要求重构前端视觉**时：须走调研纪要 → HTML 选项板（3～4 候选）→ 客户择定后再落 `DESIGN.md`（见 [design-md-seed.md](design-md-seed.md) §5） | UI 库默认样式 + 设计令牌；有 VI 直接映射；走种子时落 `docs/前端风格调研.md` + `docs/前端风格选项板.html` + 根 `DESIGN.md`，并写 `frontend.design_md` | 客户给了规范时必问映射；无 VI·要气质 **或** 重构前端视觉时必走选项板（禁止口头点名一个品牌就落库） |
| 4 调研 | 旧系统能只读访问吗？现有样表有哪些？ | 按只读四段采集 | F4 要迁入时 |
| 5 对象 | 有哪些部门和岗位？各自管什么？部门树是否作为数据范围依据？岗位是否只表示职务？ | 部门树可维护；岗位不等于权限 | 始终 |
| 6 权限 | 谁能看、办、回看、导出哪些单据？兼岗、无绑定、撤权后怎么算？数据范围用哪几档，菜单是否由后端按授权下发？ | 先查授权依据，未确认不扩大范围。主管全量须有明确授权。默认对照若依五档再叠加对象归属 | 有受限数据或多角色时 |
| 6 枚举 | 哪些下拉选项要让客户自己维护（新增、排序、删除前检查有没有被引用）？ | 状态类写死，业务分类可维护 | 始终（单人办公项目的教训） |
| 12 验收 | 哪些帐必须核对：库存、金额、计数、工资？ | 按主链列出 | 有过账类业务时 |
| 13 能力装配 | 不同客户的流程/交互有差异吗？要否设置页开闭已登记能力？（若做：入口称「能力装配」，可分流程/可视化/全局；见 capability-assembly.md；勿与 N 节技术能力库混名） | 不做 | 一套代码给多家客户时 |

### M. 研发与验收

| # | 题 | 默认 | 何时必问 | 键 |
|---|---|---|---|---|
| M1 | 浏览器验收要有头还是无头？每步间隔多久？ | 默认无头、间隔 0；点名有头时 0.5 秒 | 始终 | 测试 AGENT |
| M2 | 代码备份到哪？分支怎么管？ | GitHub 私有仓库，只保留 main + 一个过程分支 | 始终 | 研发流程 AGENT |
| M3 | 下载走哪些镜像？ | npmmirror、goproxy.cn、清华 pip、魔塔模型、daocloud 镜像 | 始终 | `.npmrc`、`GOPROXY` |

### N. 可复用技术能力

按用户明确需求从 [capabilities.md](capabilities.md) 推荐；能力项与 FE/BE/DB 技术栈分别选型，不改变 13 轴总数。

| # | 题 | 默认 | 何时必问 | 影响 |
|---|---|---|---|---|
| N1 | 合同 PDF 是否需要原件与按岗位授权的脱敏件？遮盖结果是否必须不可还原？ | 不需要 | 涉及合同、报价或对外提供 PDF 时 | `capabilities.contract_pdf_redaction`；服务端鉴权边界、文件存储和脱敏验收；详见能力库 |
| N2 | 仓储是否需要按货架/货位可视化占用并从图形定位？是否要求真实三维仿真？ | 不需要；若只需查找优先列表/平面图 | 涉及仓库空间定位、货位操作时 | `capabilities.warehouse_2_5d`；按规模选择列表、SVG 2.5D 或另行评估 WebGL/Three.js |
| N3 | 手机是否必须下载/转发 PDF（含微信）？服务器能否预装 Chrome 与中文字体？ | 不需要；若只要 PC 打印则不上服务端 PDF | E1 含手机且有单据打印/下载时 | `capabilities.mobile_print_pdf`；专册 mobile-print-pdf.md；部署禁 snap 装浏览器 |
| N4 | 是否要钉钉工作台免登？是否要钉钉工作通知？收件人是否与站内消息同一套事件？ | 不需要 | K1 含钉钉，或 K3 含钉钉推送时 | `capabilities.dingtalk_corp_app`；专册 dingtalk-corp-app.md；四键 + userid 映射；项目 SOP |
| N5 | 生产库是否要异地镜像 + 清空前备份硬闸？密钥是否与库成对备份？ | 有云/客户生产库则要 | B1 为云或客户侧且有持久化库时 | `capabilities.data_disaster_recovery`；专册 data-disaster-recovery.md；与 F5/J8 联动 |
| N6 | 附件若进私有对象存储，列表读图是否每次回源？打印 HTML 是否还要上传？ | 私有对象存储则要稳定地址 + 本机缓存 + 列表缩略图；打印 HTML 留本机 | K4 为对象存储，或已出现流量账单/签名地址抖动时 | `capabilities.object_store_media_cache`；专册 object-store-media-cache.md；上传根相对路径各现场一致 |

## 2. 联动规则（先推默认值，再决定问哪些题）

| 前提 | 推出的默认值 | 依据 |
|---|---|---|
| B1 = 客户侧 | 后端用 Go；要授权（G1）；要防泄漏（C2）；要隔离自留地（I1）；默认离线（B3） | 样板 ERP、Win7 内网项目、AI 审核项目 |
| B1 = 云服务器，且 C1 为多用户 / 高并发，或 C2 要防泄漏 | 后端用 Go | 授权签发后台 |
| B1 = 云服务器，且单人 / 低并发、不防泄漏 | 后端可用 Python；业务规则少时考虑轻后端（D1） | 单人办公项目 |
| H1 = 是，且 C3 依赖 Python 生态 | Go 主后端 + Python 侧车；客户侧时 Python 代码要编译（C2） | AI 审核项目 |
| F1 = 数据小 / 个人自用，且 F2 无并发写 | SQLite（纯 Go 驱动，免 CGO 交叉编译） | 单人办公项目、AI 审核项目 |
| F1 = 企业应用 / 稳定增长，或 F2 有并发写 | PostgreSQL，多业务 schema | 样板 ERP |
| J2 = Windows 且 J3 ≤ Win8 / Server 2012 | Go 1.20.x + GoFrame v2.7.x（钉 x/sys、otel）；`deploy.shape=single-binary` 后端托管前端（D2）；`clients.browser_min=chrome-109` | Win7 内网项目 |
| J4 需要 HTTPS，或 E3 要用摄像头，或 E2 = PWA | 必须有域名和证书 | 单人办公项目、授权签发后台 |
| H2 含本地模型 | 考虑 Docker Compose（J7）；核对内存（H4） | AI 问答项目 |

### 原型映射

| 原型 | 典型答案组合 | 实例 | init.py 支持 |
|---|---|---|---|
| `erp-go-vue-pg` | 客户侧、多用户、标准分离、PG、授权、自留地、nginx | 样板 ERP | 已支持 |
| `intranet-go-exe` | 客户 Windows 内网（含 Win7）、后端托管前端、SQLite 或 PG、授权 | Win7 内网项目 | 已支持（`deploy.shape=single-binary` + Win7 钉版本）；Win7 实机待验证 |
| `ai-go-python-sidecar` | 客户侧、Go 主业务 + Python AI 侧车、SQLite + 向量库、本地或在线模型 | AI 审核项目 | 已支持（`backend.sidecar`）；Cython 编译只出文档 |
| `ai-python-instance` | 一客户一实例、Python FastAPI + Redis、Docker、本地或在线模型 | AI 问答项目 | 暂只出文档（目录可参照侧车） |
| `light-python-sqlite` | 云单机、单人、轻后端、单 HTML、SQLite | 单人办公项目 | 已支持（`light`） |
| `saas-bff-pg` | 云端多租户、身份提供商、订阅授权 | — | Go 后端可复用 goframe overlay |

## 3. SELECTION.json 字段

`init.py` 会读取的键标 ★，其余键只用于生成文档（AGENT、架构图）和自检。

```json
{
  "identity": { "address": "<客户实填称呼，举例勿当默认>", "language": "简体中文", "expert_roles": ["ERP 业务", "贸易流程"], "audience": "业务员与主管，非技术人员" },
  "project": { "name": "acme-quote", "title": "报价管理" },
  "archetype": "erp-go-vue-pg",
  "deploy": {
    "site": "customer", "tenancy": "single", "network": "offline", "envs": ["dev", "demo", "prod"],
    "os": "linux", "os_version": "22.04",
    "shape": "nginx-split", "nginx": true, "domain": "", "https": false,
    "service": "systemd", "one_click": true, "upgrade": "keep-config-merge"
  },
  "scale": { "users": "10-50", "concurrency": "low" },
  "code_protection": "go-binary",
  "clients": { "pc": true, "mobile": "h5", "device": [], "browser_min": "chrome-109" },
  "license": { "enabled": true, "bind": "machine", "expire": true, "modules": false, "issuer": "admin" },
  "ai": { "enabled": false, "mode": "none", "data_egress": "aggregate-only", "rag": false, "stream": "sse" },
  "capabilities": {
    "contract_pdf_redaction": false,
    "warehouse_2_5d": false,
    "mobile_print_pdf": false,
    "dingtalk_corp_app": false,
    "object_store_media_cache": false
  },
  "admin_zone": true,
  "frontend": {
    "dir": "vue", "port": 5173, "create_vue": "3.24.0",
    "features": ["ts", "router", "eslint", "prettier"], "element_plus": "2.14.8",
    "design_md": null
  },
  "backend": {
    "dir": "server", "module": "acme-quote", "port": 8000, "goframe": "v2.10.5",
    "sidecar": false, "keep_docker": false, "keep_kustomize": false
  },
  "light": null,
  "database": { "engine": "pgsql", "name": "acme_quote", "user": "acme_quote" },
  "engineering": {
    "tools": ["create-vue 3.24.0", "Go 1.25 + GoFrame v2.10.5", "PostgreSQL 15", "Playwright + Chrome"],
    "skills": {
      "required": [
        {"name": "arch-jiagou", "trigger": "架构、选型或约束工程变更", "availability": "本仓库"},
        {"name": "ponytail", "trigger": "马尾辫 / be lazy / yagni / 写改审代码要极简", "availability": "companion/ponytail → install-companion-skills"},
        {"name": "grill-me", "trigger": "grillme / 压测方案或设计", "availability": "mattpocock/skills@grill-me"},
        {"name": "grilling", "trigger": "/grilling 逐题拷问", "availability": "mattpocock/skills@grilling"},
        {"name": "find-skills", "trigger": "有没有 skill / 发现安装技能", "availability": "vercel-labs/skills@find-skills"},
        {"name": "karpathy-guidelines", "trigger": "编码行为底线", "availability": "andrej-karpathy-skills"},
        {"name": "codebase-design", "trigger": "模块接口 / 加深设计", "availability": "mattpocock/skills@codebase-design"}
      ],
      "conditional": [
        {"name": "grill-with-docs", "trigger": "压测并落 ADR", "availability": "推荐"},
        {"name": "vercel-react-best-practices", "trigger": "React/前端性能写法", "availability": "推荐"},
        {"name": "ui-skill-router", "trigger": "落地页/外部设计系统/正式 UX 评审/无障碍专项", "availability": "companion/ui-skill-router"},
        {"name": "awesome-design-md", "trigger": "无 VI·要气质或重构前端视觉：调研+HTML选项板+择定 DESIGN.md（Stage 0）", "availability": "https://github.com/VoltAgent/awesome-design-md · design-md-seed.md"},
        {"name": "code-editing", "trigger": "实际修改代码时", "availability": "按执行环境确认"},
        {"name": "arch-jiagou/test-acceptance.md", "trigger": "制定或执行验收时", "availability": "技能内置专册"}
      ]
    },
    "agent_workflow": {
      "path": "按风险选择单 Agent 或完整多 Agent",
      "stages": ["澄清", "只读调研", "任务书/PRD", "实现", "真实验收", "独立审查"],
      "review": "遵循继承准则的模型差异要求；不满足时明确降级；接受同模降级后须角色/立场切换做实，禁自圆其说"
    }
  }
}
```

★ init.py 读取的键：`frontend.*`、`backend.*`、`database.engine/name/user`、`deploy.os/os_version`（Win7 校验）。`frontend.design_md`（可选：`{ "source": "awesome-design-md", "brand": "<slug>", "path": "DESIGN.md", "url": "…", "research": "docs/前端风格调研.md", "options_board": "docs/前端风格选项板.html" }`）只作选型与 AGENT 登记，**不**由 init 自动下载上游 md；命中选种流程时 `research` / `options_board` 须指向已落文件。`capabilities.*`、`engineering.*` 用于选型记录和验收约束，不触发代码生成。skills 记录名称、适用触发条件与可用性；工作流记录路径、阶段和审查方式，不得只列工具名。旧字段 `admin_zone` 被忽略；所有项目统一生成 `admin/`，E2E 入口固定为 `admin/scripts/e2e_launch.py`。

- 后端托管前端（单 exe 交付，无 nginx）：`"deploy": { …, "shape": "single-binary" }`。
- 浏览器下限：`"clients": { …, "browser_min": "chrome-109" }` 会写进前端 `build.target`。
- 开 Python 侧车：`"backend": { …, "sidecar": { "dir": "sidecar", "port": 18002 } }`（需 Python 3.11+）。
- 轻后端：不写 `frontend`、`backend`，改写 `"light": { "dir": "app", "port": 8080 }`（需 Python 3.9+）。

版本号是 2026-11 实测通过的组合：create-vue 3.24.0、Element Plus 2.14.8、GoFrame v2.10.5（Go 1.25）。Win7 线已实测：Go 1.20.14 + GoFrame v2.7.0 + x/sys v0.15.0 + otel v1.21.0 + SQLite，后端托管前端，verify 全过并交叉编译出 Windows exe；Win7 实机运行待验证（验证包步骤见 `scaffold/goframe.md`）。升级任何版本都要重跑 `scaffold/verify.py`，并同步 `scaffold/vue3.md`、`scaffold/goframe.md` 的基线表。
