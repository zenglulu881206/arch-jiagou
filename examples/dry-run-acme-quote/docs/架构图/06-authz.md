# 06 权限

```mermaid
flowchart TB
  Login[登录会话] --> PagePerm[页面权限]
  PagePerm --> Menu[侧栏]
  Login --> Action[后端核对动作权限]
  Action --> Scope[数据范围]
  Scope --> Staff[业务员按bill_manager]
  Scope --> LeadFull[主管全量须有授权依据]
  Revoke[停用改密改角色] --> Login
```

业务员按 `bill_manager` 收窄。主管全量须在授权依据中写明，角色名本身不授予全量。
