# admin 开发自留地（硬）

## 职责

- 放：一键打包部署、数据清洗/离线预处理、授权签发私钥与工具、E2E/调试脚本、验收闸门脚本。  
- 不放：客户生产运行必需且应随包的唯一资产（验签公钥等仍在 server/运行时树）。

## 边界（硬）

1. **不进部署包**：整树 `admin/`、签发私钥、客户旧原始数据、本机调试库 dump。  
2. **业务运行不得依赖 admin 中的文件**；现场无 `admin/` 时业务仍须可运行。  
3. 禁止在业务代码树下平行堆放自留地能力（如 `server/**/deploy` 再藏签发私钥）。  
4. E2E 只认本目录统一 launch（默认 `scripts/e2e_launch.py`）。已定案 UI 闸使用 `scripts/check-agreed-ui-defaults.py`，选择器/可滚清单表头固定闸使用 `scripts/check-picker-header-pin.py`，定稿锁硬闸使用 `scripts/check-sealed-locks.py`，反馈记录结构检查使用 `scripts/check-feedback-record.py`。登记 `admin/sealed/registry.yaml`，解锁 `admin/sealed/active-unlocks.yaml`。入锁和解锁须用户询问确认。
5. 架构图：02 容器虚线外、07 密钥、08 部署须与本边界一致。

## 部署与容灾（演练占位）

- 本演练无真实异地机；有生产库的项目须落容灾双轨、深合并，以及动生产库（备份→本地还原→测通→Excel 底账；禁戳业务 `updated_at`）。有一键部署时按 IP 选节点、配置按节点绑定，上传须显示进度。

## 验证

- 打包清单人工核对：无 admin 整树、无私钥、无旧原始数据。  
- `check-harness.py` 检查本文件与脚本入口存在。  
- 有反馈记录时运行 `check-feedback-record.py`，只检查结构，不替代行为验收。
