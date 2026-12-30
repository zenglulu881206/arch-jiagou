# 02 容器

```mermaid
flowchart TB
  subgraph runtime [客户现场运行包]
    Browser[浏览器]
    Nginx[nginx]
    Web[vue dist]
    API[Go GoFrame API]
    Session[会话存储]
    PG[(PostgreSQL acme_quote)]
    Browser --> Nginx
    Nginx --> Web
    Nginx -->|"/api"| API
    API --> Session
    API --> PG
  end
  subgraph adminZone [开发自留地不进包]
    Pack[pack.sh]
    CaKey[签发私钥]
    ETL[Excel清洗]
  end
  User[业务用户] --> Browser
  AdminUser[系统管理员] --> Browser
  Pack -.->|"产物"| runtime
  CaKey -.->|"license"| runtime
```

监控与接口文档不对公网匿名开放。会话落点在登录功能落地后与现状对齐。
