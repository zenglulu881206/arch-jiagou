# 决策轴（13）

每轴必须：**选定** + **否决** + **代价一句**。选定须能在对应架构图中看见边界。

| # | 轴 | 常见选项 | 对应图 / 详文 | 定案提示 |
|---|---|---|---|---|
| 1 | 技术栈 | FE/BE/DB/**接口接入**/加解密/授权/形态；**前后端脚手架必须写入 AGENT**；前后端工程横切（分页/异步/竞态/队列/鉴权态/防抖；并发锁/负载/性能/安全） | 02,03,04,07；[scaffold.md](scaffold.md)；[frontend-engineering.md](frontend-engineering.md)；[backend-engineering.md](backend-engineering.md)；[crypto-license.md](crypto-license.md) | 按 [interview.md](interview.md) B–F 节联动规则定（客户侧首选 Go；数据大选 PG、小选 SQLite）；默认 Vue3+EP+Vite+TS + GoFrame + PG；接口契约进 api/；AGENT 禁缩成口号；工程横切唯一入口须落 AGENT |
| 2 | 业务流程 | 主链；下推自动/手动；**唯一进度事实**；流程衔接/回跳/进行态/行按钮；权限不越界 | 09；[flow-family.md](flow-family.md) | 禁止 BPM 当进度真相；无主观决策→自动下推；第二跨模块链起强制写入流程族 |
| 3 | 样式统一 | 设计令牌唯一入口；header/侧栏/表/钮/报错/标题/抽屉/弹窗/tooltip…；PC+手机；选择器/选择池表头固定（Vue+EP 默认表定高）；无 VI·要气质或重构前端视觉时：调研→HTML 选项板→择定 awesome `DESIGN.md` | 04；[frontend-ui.md](frontend-ui.md)；[design-md-seed.md](design-md-seed.md) | 弹窗三类写死入口；举例非穷举；禁平行皮肤；禁口头点名落库；种子与生成 skill 分工不重叠；表头固定否决整窗滚走表头与页内 sticky |
| 4 | 规范调研 | 菜单路径、字段集(编码/名称/示例/含义)、布局、交互；有旧系统则只读四段 | 01；[research-survey.md](research-survey.md) | 生产零写入；字段进 PRD/说明书不进通用 AGENT |
| 5 | 对象约束 | 行业、专业视角、部门、岗位；读者=操作者 | 01,06；[audience.md](audience.md)；[ruoyi-essence.md](ruoyi-essence.md) | 对象错则文案/权限/验收全漂；细表进特化。部门树支撑数据范围；岗位是职务，不直接等于权限 |
| 6 | 权限 | 菜单粗线、按钮、字段分组、**数据范围**（默认对照若依五档再叠加对象归属）、金样（员/主管） | 06；[module-gold.md](module-gold.md)；[ruoyi-essence.md](ruoyi-essence.md) | 按动作和实际授权确定范围，角色名不授予全量；双闸；第二域复用先立金样。动态菜单由后端下发 |
| 7 | 打包部署 | nginx；版本对齐；部署范围；库更新；**config 深合并**；**静默切换+失败回滚**；**按 IP 选节点 + 节点管理 + 首次配置**；**上传进度可见**；**数据容灾双轨**（异地镜像+清空硬闸；密钥成对） | 08；[deploy-ops.md](deploy-ops.md)；[data-disaster-recovery.md](data-disaster-recovery.md) | 开发自留地不进包；有生产库则容灾不可否决无理由；多机禁止共用一份「上次配置」 |
| 8 | 复用/手术刀 | 标准目录；**高复用低冗余**；前端复用组件+统一样式；后端复用函数；**公共源同源只认唯一源**；手术刀禁扩范围 | 03,04；[surgical-reuse.md](surgical-reuse.md)；[scaffold.md](scaffold.md) | 写前检索；禁同构另造；禁平行真相 |
| 9 | 数据硬约束 | 模式划分；内部ID(nanoid等)+外部code；落表/删除作废/前缀/业务日/迁移边界；源头同步；**双说明书** | 05；[data-protection.md](data-protection.md)；[dual-source-docs.md](dual-source-docs.md) | 类别可扩展，举例非穷举；ERP 强制双说明书 |
| 10 | 文档唯一入口 | PRD / 双说明书 / 金样 / 架构图 / **项目特化** 分入口；架构 Agent ≠ 特化目录 | 架构图；dual-source；module-gold；[project-specific.md](project-specific.md) | 禁平行副本；特化不进 agent/AGENTS-* |
| 11 | 加解密与授权 | 见 crypto-license.md；后端安全韧性（越权/入参/防重放/留痕/信息收敛）见 backend-engineering §4；登录会话、默认口令、监控台暴露、注入与下载检查见 [ruoyi-essence.md](ruoyi-essence.md) | 07；03 | 分场景选型；鉴权后端强制双闸。生产禁用出厂口令与示例密钥 |
| 12 | 验收与研发流程 | 真实交互、多帐核对、完成审查、log；并发/幂等/越权直调/限流/慢路径/脱敏留痕纳入验收 | —；[backend-engineering.md](backend-engineering.md)；[frontend-engineering.md](frontend-engineering.md) | 测完即清；工程横切类别按链扩展 |
| 13 | 能力装配 | 开闭已登记业务能力 / 不做；设置页金样见 [capability-assembly.md](capability-assembly.md)（三分 Tab：流程/可视化/全局）；技术能力另见 [capabilities.md](capabilities.md) | 09；flow-family；capability-assembly；按能力对齐相关图 | 只登记确有需求的能力；编码不丢、可改开关只一处；装配可裁剪图与写路径；不得另起可写流程态/BPM/拖拽编排；不得把能力选中冒充已实现；禁止与技术能力库混名 |

## 选型表示例行

```text
轴2 业务流程 | 选定: 唯一进度事实+流程族A–H; 下推按主观决策; 讲解图≠进度 | 否决: 可写process_status; BPM引擎 | 代价: 须维护链builder与升级补数
轴12 | 选定: 先脚本(正/反/极限/非正常同矩阵)→Chrome真实交互默认无头(点名有头0.5s)；验收含样式/计算/同步/多帐/细节；测完即清 | 否决: 无脚本点测; API造中段冒充交互; 草草验收 | 代价: 脚本维护
轴9/10 | 选定: docs/数据库说明书.md + docs/计算公式说明书.md 双事实源 | 否决: PRD内抄可执行公式; 平行数据字典 | 代价: 改表/改算法必须同轮更新说明书
轴6 | 选定: 功能权限与数据范围分开；组织五档加本域匹配键；模块金样承载列表分型 | 否决: 各域私造范围哲学；角色名自动全量；前端藏菜单冒充授权 | 代价: 第二域前先写金样PRD
```
