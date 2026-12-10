# 08 打包部署

```mermaid
flowchart LR
  Dev[开发机] -->|pack| Artifact[安装包]
  Artifact -->|scp| Target[目标机]
  Target --> Deploy[deploy脚本]
  Deploy --> Nginx[nginx]
  Deploy --> App[应用目录]
  Deploy --> DB[(业务库)]
  Deploy -.->|深合并保留| Cfg[现场 config]
  Deploy -.->|失败回滚| Prev[*.prev]
  DB -.->|轨A 每日镜像| BkDB[(镜像库 异地名)]
  DB -.->|轨B 清空前定点包| PreClear[备用机 pre-clear]
```

版本对齐：{{VERSION_PIN}}  
config：{{CONFIG_MERGE_POLICY}}（默认：保留现场 + 按 example 深合并补缺键；密钥/license/数据目录永不覆盖）  
回滚：{{ROLLBACK}}（默认：静默切换失败 → 恢复 `*.prev` 并拉起上一版）  
容灾：{{DATA_DR}}（有生产库：异地镜像库名 ≠ 业务库名；清空前定点包失败拒清；密钥与 dump 成对；详见 data-disaster-recovery.md）  
运维专册：deploy-ops.md
