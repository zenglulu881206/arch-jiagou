# 05 数据域

```mermaid
flowchart LR
  subgraph db [业务库]
    Core[core身份与主数据]
    DomA[业务域A]
    DomB[业务域B]
    Mig[schema_migration]
  end
  App[应用] --> Core
  App --> DomA
  App --> DomB
  Mig -.->|迁移登记| db
```

生成后换成真实 schema 名（可多个域节点）。  
身份域含账号、部门、岗位、角色、菜单、字典、参数、登录与操作日志；与业务单据分域。  
`public`：{{PUBLIC_POLICY}}  
单据落表 / ID：{{DATA_ID_POLICY}}
