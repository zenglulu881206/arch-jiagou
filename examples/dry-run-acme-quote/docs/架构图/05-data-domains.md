# 05 数据域

```mermaid
flowchart LR
  subgraph db [acme_quote]
    core[core身份与主数据]
    sales[sales]
    mig[schema_migration]
  end
  App[应用] --> core
  App --> sales
  mig -.->|迁移登记| db
```

`core` 含账号、角色、菜单、字典。`public` 空。单据头 `bill_` / 行 `line_`；数据ID nanoid24。
