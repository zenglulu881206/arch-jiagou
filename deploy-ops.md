# 打包部署运维（深合并 · 静默切换 · 回滚 · 日志可见）

通用部署约束：一键升级时**少打断生产、少丢配置、失败能回到上一版**。  
升格时机：有 `admin/release` 或等价一键包、云/客户机重复部署。写 admin AGENT、架构图 08、访谈 J 节时读本文件。

与 [data-disaster-recovery.md](data-disaster-recovery.md) 分工：本册管**应用二进制 / 前端静态 / config**；容灾册管**业务库与解密密钥**。与 [mobile-print-pdf.md](mobile-print-pdf.md) 叠加：部署禁 snap 装浏览器、日志流式可见。与 [object-store-media-cache.md](object-store-media-cache.md) 叠加：上传根目录进 example、部署建目录，现场 config 仍只深合并。

## 1. 现场配置：保留且深合并

| 规则 | 说明 |
|---|---|
| **永不覆盖** | 现场已有 `config.yaml`、密钥 env、license、数据目录 → 更新包不得用包内文件直接盖掉 |
| **深合并补缺** | 按包内 `config.example.yaml`（或等价）递归补**没有的键**，已有值不动 |
| **新键只改模板** | 禁止为每个新配置在 `deploy.sh` 里堆一次性补丁；只加进 example，合并脚本统一处理 |
| **search_path 等同构清单** | schema 与代码同轮对齐；**GoFrame `pgsql:…@tcp/db` link 禁止空格拼 `search_path=`**；优先 `schema.table` |

反例：整文件覆盖 config；往 gf link 拼 search_path 导致后端起不来。

## 2. 静默切换与失败回滚

1. **先落盘、后短切**：新后端落到 `app.new` 再原子改名；前端旧目录改 `web.prev` 再切新包；旧进程继续对外，就绪后再短重启 / reload。  
2. **禁止**「先停服 → 漫长装依赖/编译」当普通更新主路径（独占建库、`--rebuild-db` 除外）。  
3. **失败自动回滚**：新版本健康检查失败或中途异常 → 恢复 `*.prev` / `config.yaml.prev` 并拉起上一版；一键脚本远端失败后二次探活，不通再拉旧版。  
4. **陷阱**：仅靠 shell `ERR` 不够——函数内失败未必触发；`wait_backend` 类步骤须**显式**回滚。`set -o errtrace` 作辅助。  
5. **库结构迁移**一般不在「自动回滚应用」范围内；破坏性库操作走容灾定点包。

## 3. 远程日志必须看得见

| 规则 | 说明 |
|---|---|
| **流式** | SSH 远端用 `tee` 写日志；本机实时刷出；禁止整段缓冲到结束才打印（会像死机） |
| **长步骤可跳过** | 可选装浏览器/字体：已有则跳过；缺则装；**失败不阻断**业务主部署（打印能力另告警） |
| **禁 snap 装浏览器** | Ubuntu 非交互下 `apt install chromium` 常走 snap 卡住；应用官方 `.deb` 或跳过（见手机 PDF 专册） |

## 4. 端口与进程

- 约定端口**已占用 = 已有服务在跑**：复用，不换端口另起第二份；需新代码生效时征得同意再重启既有进程。  
- `verify` / 本机验收：端口占用应失败或复用策略写清，禁止默默改端口「跑通」。

## 5. 写入 harness

| 落点 | 写什么 |
|---|---|
| `admin/AGENTS.md` | 深合并、静默切换、失败回滚、日志 tee、不进包清单 |
| 架构图 08 | pack → 目标机；config 保留；prev 回滚；可选备用机（容灾） |
| 访谈 J8 | 默认即上表；否决「覆盖 config / 先停服长装」须写代价 |

## 6. 验收清单

- [ ] 现场改过的 config 键，更新后值仍在；example 新增键出现在现场  
- [ ] 普通更新窗口内外仍可访问，仅短切中断  
- [ ] 故意弄坏新包健康检查 → 自动回到上一版且 `/hello`（或等价）通  
- [ ] 一键部署全程有流式日志；人为拉长步骤时本机仍持续有输出  


## 7. Go + Vue 一键包常见坑（2026-12 实锤）

| 坑 | 正确做法 |
|---|---|
| root 下 `$SUDO_CMD -u postgres` → `-u: command not found` | `runuser` / `psql_as_postgres` |
| `re.sub(..., rf'\\1{password}')` 密码以数字开头炸 | lambda 拼接 |
| 深合并给 gf link 加 `search_path=` | 禁止；全限定表名；合并脚本剥离误拼 |
| `"/tmp/gsessions/default" is not writable` | `server.sessionPath` → `/opt/<app>/data/sessions` 并 chown |
| 健康检查失败无日志 | `wait_backend` 失败打 `journalctl`/`systemctl status` |
| 密码想写进一键脚本又进 git | `admin/release/.deploy.env`（gitignore）`SSHPASS=`；禁入口令入库 |

绿场最小集：`pack.sh` / `pack-and-deploy.sh` / `ubuntu/deploy.sh` + nginx/service/example/merge；migrations 进包。

## 当前依据

样板 ERP：`merge_field_config` 深合并；`xt-go.new` / `web.prev` 静默切换；失败回滚；部署 `tee`；清空前容灾闸与本册并行。
在线名片（businesscard）：GoFrame linux/amd64 + Vue dist；`/opt/businesscard`；§7 坑位。
