# 06 权限与数据范围

```mermaid
flowchart TB
  Login[登录会话] --> PagePerm[页面can_view_can_edit]
  PagePerm --> Menu[侧栏菜单]
  PagePerm --> Buttons[按钮与字段]
  Login --> Action[后端核对动作权限]
  Action --> Scope[核对授权范围与对象归属]
  Scope --> Read[按范围读取与汇总]
  Scope --> Write[写事务内复核任务和状态]
  Scope --> Deny[缺必要绑定则空集或拒绝]
  Revoke[停用改密改角色缩范围] --> Login
```

匹配键：{{SCOPE_KEY}}  
数据范围默认档：全部 / 自定义部门 / 本部门 / 本部门及下级 / 仅本人；再叠加对象归属。角色名不授予全量。  
双闸：按真实授权控制前端展示和后端读写。全量范围需标明授权依据。  
{{AUTHZ_NOTES}}
