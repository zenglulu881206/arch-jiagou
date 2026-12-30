# 08 部署

```mermaid
flowchart LR
  Dev[开发机] -->|"选节点或首次配置"| Pack[pack]
  Pack --> Art[tar.gz]
  Art -->|"上传并显示进度"| Target[Ubuntu]
  Target --> Deploy[deploy.sh]
  Deploy --> Nginx[nginx]
  Deploy --> App[应用目录]
  Deploy --> PG[(PG15)]
```

config 保留且按 example 深合并。节点按 IP 选择，配置按节点绑定。
