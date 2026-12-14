# admin 开发自留地（硬）

## 职责

- 放：一键打包部署、数据清洗/离线预处理、授权签发私钥与工具、E2E/调试脚本、验收闸门脚本。  
- 不放：客户生产运行必需且应随包的唯一资产（验签公钥等仍在 server/运行时树）。

## 边界（硬）

1. **不进部署包**：整树 `admin/`、签发私钥、客户旧原始数据、本机调试库 dump。  
2. **业务运行不得依赖 admin 中的文件**；现场无 `admin/` 时业务仍须可运行。  
3. 禁止在业务代码树下平行堆放自留地能力（如 `server/**/deploy` 再藏签发私钥）。  
4. E2E 只认本目录统一 launch（默认 `scripts/e2e_launch.py`）；已定案 UI 闸 `scripts/check-agreed-ui-defaults.py`；定稿锁硬闸 `scripts/check-sealed-locks.py`（登记 `admin/sealed/registry.yaml`，解锁 `admin/sealed/active-unlocks.yaml`；入锁/解锁须用户询问确认）。  
5. 架构图：02 容器虚线外、07 密钥、08 部署须与本边界一致。

## 部署与容灾（有生产库时必写落点）

1. **现场 config**：保留已有 `config.yaml` / 密钥 env；按 example **深合并**补缺键；新键只改模板（见 skill `deploy-ops.md`）。  
2. **静默切换 + 失败回滚**：先落盘再短切；失败恢复 `*.prev`；普通更新禁止先停服漫长装包。  
3. **数据容灾双轨**（见 skill `data-disaster-recovery.md`）：日常异地镜像（专用镜像库名，禁动备份机业务库）+ 清空/覆盖前定点包（失败拒清）；**密钥与库成对**。  
4. **远程日志流式**（`tee`）；可选装浏览器禁 snap、失败不阻断业务部署。  
5. 入口命令与凭据样例路径写在本文件或项目 CLOUD 备忘；Secret 不进仓。

## 验证

- 打包清单人工核对：无 admin 整树、无私钥、无旧原始数据。  
- `check-harness.py` 检查本文件与脚本入口存在。  
- 有容灾时：镜像 `--check`、清空断网拒清、成对恢复口径可人工演练。  
