# 手机端 PDF 下载与打印（Chrome Headless）

通用架构约束：面向「手机 H5 / 微信内置浏览器」要拿到可保存、可转发的 PDF。**禁止**写入具体业务单据名；业务模板挂在项目打印目录。

升格时机：手机要「下载 PDF / 分享 PDF」，或生产 PDF 出现空白页、中文方框（tofu）、一键部署卡住；以及单据打印分页、行高、表内图片高度时。选型 / 写前后端 AGENT / 部署脚本时读本文件。

与 [capabilities.md](capabilities.md)「合同 PDF 脱敏」分工：本条管**生成与下发通道**；脱敏管**内容遮盖与授权**。可并存。

## 1. 定案：服务端出 PDF，手机只收文件

| 端 | 做法 | 禁止 |
|---|---|---|
| **PC 宽屏（普通浏览器）** | 服务端 PDF 标签预览，或 `window.print()` / 「另存为 PDF」 | 为 PC 另造第二套引擎除非有批打需求 |
| **钉钉电脑** | 同 PDF 通道 → JSAPI `openLink` → **系统浏览器**预览；**不**在钉钉内代点打印机。须本机取消「链接优先在钉钉导航栏打开」「工作台应用内的所有页面都在钉钉内打开」——否则 PDF 被吞成端内页且 onSuccess | 钉钉端内 `window.print`；把端内落点当接口故障乱改 openLink。细则见 [dingtalk-corp-app.md](dingtalk-corp-app.md) §4.1 |
| **手机（含微信）** | 先选「下载 PDF」或「下载图片」→ `POST` **prepare** → 服务端 Chrome headless 渲成文件并登记**短时 token** → 前端用 **HTTPS 真链**（`/download/{token}`，对齐签名 URL）同页打开 / 长按 / Web Share；**禁止** blob+弹窗当主路径 | 指望手机 `window.print()` 当主路径；微信/iOS 里 `blob:` 弹窗或假 `a[download]` |
| **钉钉手机** | 分享/下载**真文件**（与上同 prepare） | 用 `openLink` 甩下载 URL（会变成「分享链接」） |
| **临时文件** | prepare 落系统临时目录，短时有效（约 5 分钟）后清；直出兼容路径仍可响应后删；禁止落业务附件库当永久件 | 把打印 PDF 当业务附件长期存（除非产品明确要求归档） |

判据：手机浏览器打印对话框不稳定、页边距不可控、无法可靠「保存到文件」——所以主路径必须是**文件下载**，不是系统打印对话框。

## 2. 前端要点

1. **宽屏走本机打印，窄屏走固定 PDF/图片 prepare**（常用断点 ≤768）。同一套打印 HTML 模板，两端入口分流。
2. **主路径用短时 HTTPS 下载链（本地 token ≈ OSS 签名 URL）**：登录 `POST` prepare 拿 `url`/`token`；`GET /download/{token}` 可不带 Bearer（`<img>` / `location`）；忌 blob 弹窗与「先 `window.open` 空白页再异步填」。
3. **iOS/微信存图三档**：① HTTPS + Web Share；② 预览用 **https 真链图**（`blob:` 长按常无「存储图像」；data: 仅作兜底）；③ 点「打开图片」进系统浏览器再长按。勿把预览塞进会挡 `-webkit-touch-callout` 的弹层。生产须 HTTPS。
4. **截图按纸面尺寸**：视口 = A4（或三联单毫米）CSS 像素（96dpi），与 PDF `@page` 同口径；短单下方留白是纸面余白，禁止再按内容裁成非纸面比例。
5. **文件名带业务单号**：`Content-Disposition` 与前端 `download` 名一致；中文文件名用 RFC 5987。
6. **失败文案面向操作者**：区分「本机未装 Chrome」「服务器缺中文字体」「超时」——不要只丢 HTTP 500。
7. **纸面分页按可印高度装满**：分页拆表按当前纸型可印高度尽量装满一页。禁止固定行数（如每页 5 行）提前换页，导致上页大片留白。字号不压缩；禁止把剩余空白均分拉高行。末页预留签核/备注。空间不够才换页。
8. **表内图片必须封顶**：明细行产品图/缩略图高度认项目已登记的现行最高，禁止按原图像素长高。高质量大图若无上限，会单独占满一页。说明大图另页另设上限，不套明细缩略图高度。

## 3. 服务端要点（Chrome Headless）

1. **可执行文件查找顺序**（写进 config 示例与运维说明）：
   - 配置项显式路径（如 `print.chromePath`）
   - 环境变量（项目自定前缀即可）
   - 常见绝对路径：`google-chrome-stable` / `chromium-browser` / `chromium` / macOS `Google Chrome.app/...`
2. **Linux 无图形环境**必须带：`--headless=new`、`--no-sandbox`、`--disable-gpu`、足够 `--virtual-time-budget` / 等网络空闲；页面用 `file://` 或内嵌 HTML，**同源字体可加载**。
3. **纸张与边距**：与 CSS `@page` 一致；手机「下载 PDF」用的纸型跟业务打印模板走，禁止前端再套一层缩放冒充。
4. **超时与体积**：单次渲染设硬超时；PDF 过大时接口直接失败并提示，禁止无限挂起。

## 4. 中文不方框（tofu）——必装 CJK 字体

根因几乎总是：**渲染机没有中文字体**，或 CSS 只写了 macOS 字体名（如单写 `PingFang SC`），Linux 回落失败。

定案：

1. **系统包**（Debian/Ubuntu 系优先）：`fonts-noto-cjk`（或等价 Noto Sans CJK）；安装后 `fc-cache -f`。
2. **CSS 字族回退**（打印专用样式，顺序示例）：

   ```css
   font-family: "Noto Sans CJK SC", "Noto Sans SC", "Source Han Sans SC",
     "PingFang SC", "Microsoft YaHei", "WenQuanYi Micro Hei", sans-serif;
   ```

3. **进程环境**：服务 / headless 子进程 `LANG` / `LC_ALL` 建议 `zh_CN.UTF-8`（或 `C.UTF-8` + 已装 CJK），避免部分环境按 locale 选错字体。
4. **部署探测**：一键部署或健康检查可 `fc-list :lang=zh` 抽样；**缺字体只告警或可选安装**，不要静默当成功。

验收：任意含客户名 / 中文地址 / 金额大写的样张，PDF 内中文为真字，不是方框（tofu）或空白。

## 5. 一键部署：浏览器与日志

| 规则 | 说明 |
|---|---|
| **部署汇总「缺才装」** | 一键包内 `ensure-print-runtime.sh`：fontconfig / zh_CN.UTF-8 / fonts-noto-cjk / Google Chrome **.deb**；已齐跳过；失败只告警 |
| **禁止 snap 装 chromium** | `apt install chromium` 易卡死一键部署；只允许官方 chrome `.deb` 或手工预装 |
| **远程命令输出必须流式可见** | SSH 远端用 `tee` 写日志；禁止整段缓冲到结束才打印 |
| **缺 Chrome ≠ 整包失败** | 业务主进程仍可起；打印接口返回明确原因；部署摘要标黄即可 |

应急（文档可抄，按发行版改包名）：

```bash
# 字体（示例）
sudo apt-get update && sudo apt-get install -y fonts-noto-cjk
sudo fc-cache -f

# Chrome：用官方 .deb 或已存在的 google-chrome-stable，避免 snap chromium
```

## 6. 安全与权限

1. 打印接口**必须登录鉴权**；按单据读权限校验，禁止「知道 URL 就能打任意单」。
2. HTML 模板内禁止注入未转义用户 HTML（XSS → 读 Cookie / 内网）。
3. Headless 参数禁止随意加 `--disable-web-security` 进生产。
4. AppSecret、数据库口令等**不得**打进 PDF 页脚调试信息。

## 7. AGENT / PRD 落点

| 落点 | 写什么 |
|---|---|
| 前端 AGENT | 宽屏 print vs 窄屏 PDF 分流；blob 下载；断点；纸面按高度装满；表内图片封顶 |
| 后端 AGENT | 打印路由、Chrome 查找、临时文件、鉴权 |
| 部署 / admin | `chromePath` 示例、禁 snap、字体探测、SSH 日志 tee |
| 能力装配（若有） | 可选关「服务端 PDF」；关掉后手机入口隐藏或提示 |

## 8. 反模式

| 反模式 | 后果 |
|---|---|
| 手机主路径用 `window.print()` | 微信/iOS 无法稳定保存文件 |
| CSS 只写 `PingFang SC` | Linux PDF 中文方框 |
| 部署脚本安装 `chromium` snap | 一键部署假死 |
| 远程 SSH 缓冲全量输出 | 「卡住」无法看到卡在哪一行 |
| 打印 PDF 不鉴权 | 单据外泄 |
| 与合同脱敏混成一个「PDF 开关」 | 通道与内容策略纠缠，难关 |
| 分页按固定行数截断 | 上页留白、下页只剩一两行 |
| 表内图片不封顶 | 一张高清图占满整页 |

## 9. 验收清单

- [ ] 手机（含微信）能下载到可打开的 PDF，文件名含单号
- [ ] 手机可选「下载图片」得到 PNG，版式与 PDF 同源、可分享/长按保存
- [ ] PDF / 图片中文、金额、表格不错位、无 tofu
- [ ] 服务器卸掉 Chrome 时接口失败原因可读；主站其它功能仍可用
- [ ] 一键部署全程有流式日志；不因装浏览器挂死
- [ ] 无权限用户不能打他人单据
- [ ] 空间够时一页尽量打满，不因固定行数提前换页；字号不缩小
- [ ] 表内产品图不超过项目现行最高；说明大图另页另封顶
