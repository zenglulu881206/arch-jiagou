#!/usr/bin/env python3
"""
harness 机器自检：把 SKILL.md 第 7 步能机器判定的项变成脚本，失败即退出码 1。

用法：python3 check-harness.py --target <项目根目录> [--selection SELECTION.json]

检查项：
1. 必备根级骨架目录、文件齐全（按 SELECTION 判断前端/后端/架构图九幅）。
2. 文档无残留占位符 {{…}} / __XXX__。
3. 根 AGENTS.md 第一章是「0. 按需加载」，链到架构图；必须存在 agent/AGENTS-继承准则.md（§2/§3/§4 全文）并在根登记。
4. 分层 AGENT 含对应模板的全部二级标题（模板是唯一标准，禁止缩成摘要）。
5. 脚手架增量目录：overlay 里的每个目录在项目里真实存在，且在对应 AGENT 里有登记。
6. 架构图：Mermaid 围栏首行是合法图类型；索引每幅图有状态（测试骨架/骨架/与现状一致/过期/N/A）。
   加 --render 时用真实 mermaid（12.3.0，首次从 npmmirror 下载到 ~/.cache）在浏览器里逐块渲染，语法错误逐条报出。
7. Markdown 相对链接可达。
"""
import argparse
import json
import re
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
TEMPLATES = SKILL / "templates"
OVERLAY = SKILL / "scaffold" / "overlay"

LAYER_AGENTS = {
    # 继承准则用 check_root 做全文锚点检查（含 {{USER_ADDRESS}} 替换后标题会变，不走进分层标题全等）
    "agent/AGENTS-后端.md": "AGENTS.backend.md",
    "agent/AGENTS-数据.md": "AGENTS.data.md",
    "agent/AGENTS-测试.md": "AGENTS.test.md",
    "agent/AGENTS-研发流程.md": "AGENTS.workflow.md",
    "agent/AGENTS-侧车.md": "AGENTS.sidecar.md",
    "agent/AGENTS-轻后端.md": "AGENTS.light.md",
}
DIAGRAMS = [
    "01-system-context.md", "02-containers.md", "03-backend-layers.md",
    "04-frontend-shell.md", "05-data-domains.md", "06-authz.md",
    "07-license-crypto.md", "08-deploy.md", "09-business-flow.md",
]
STATUSES = ("测试骨架", "骨架", "与现状一致", "过期", "N/A")
CONSTRAINT_DOMAINS = (
    "项目范围与协作", "技术栈与工程工具", "Agent、技能与研发工作流",
    "架构与目录", "数据与命名", "API 与集成",
    "业务流程与权限", "前端", "后端", "测试与验收", "部署与运维",
    "安全与隐私", "文档与变更跟踪", "开发自留地",
)
MERMAID_TYPES = (
    "flowchart", "graph", "sequenceDiagram", "classDiagram", "stateDiagram",
    "erDiagram", "journey", "gantt", "pie", "C4", "mindmap", "timeline",
)
PLACEHOLDER = re.compile(r"\{\{[^}]*\}\}|__(APP|FE|DB|SIDECAR|LIGHT)_[A-Z_]*[A-Z]__")
SKIP_DIR_PARTS = {"demo", "health", "aidemo"}

MERMAID_VERSION = "12.3.0"
MERMAID_CACHE = Path.home() / ".cache/arch-jiagou" / f"mermaid-{MERMAID_VERSION}.min.js"
NPM_MIRROR = "https://registry.npmmirror.com"

failures = []


def fail(msg: str):
    failures.append(msg)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def headings(text: str):
    """取二级标题文本（去掉序号差异以外原样比较）。"""
    return [line[3:].strip() for line in text.splitlines() if line.startswith("## ")]


def harness_docs(root: Path):
    """本脚本负责检查的文档集合：AGENT、架构图、项目特化、选型表。"""
    docs = [root / "AGENTS.md", root / "SELECTION.md", root / "admin/AGENTS.md",
            root / "docs/约束登记表.md"]
    docs += sorted((root / "agent").glob("*.md"))
    docs += sorted((root / "docs/架构图").glob("*.md"))
    docs += sorted((root / "docs/项目特化").glob("*.md"))
    return [p for p in docs if p.exists()]


def check_required(root: Path, sel: dict):
    required = ["AGENTS.md", "SELECTION.md", "docs/项目特化/README.md", "docs/架构图/README.md",
                "docs/约束登记表.md", "docs/QA手册/README.md",
                "admin/scripts/e2e_launch.py",
                "admin/scripts/check-agreed-ui-defaults.py",
                "admin/scripts/check-picker-header-pin.py",
                "admin/scripts/check-sealed-locks.py",
                "admin/sealed/registry.yaml",
                "admin/sealed/active-unlocks.yaml",
                "agent/AGENTS-继承准则.md", "admin/AGENTS.md",
                "agent/AGENTS-数据.md", "agent/AGENTS-测试.md", "agent/AGENTS-研发流程.md",
                "log/反馈沉淀/记录模板.md", "admin/scripts/check-feedback-record.py"]
    # 有跨模块长链选型时须项目内流程全文；无则登记表标不适用即可（不强制缺文件）
    if (sel.get("axes") or {}).get("flow_family") or sel.get("flow_family"):
        required.append("agent/AGENTS-流程.md")
    if sel.get("frontend") or sel.get("light"):
        required.append("agent/AGENTS-前端.md")
    if sel.get("backend"):
        required.append("agent/AGENTS-后端.md")
    if (sel.get("backend") or {}).get("sidecar"):
        required.append("agent/AGENTS-侧车.md")
    if sel.get("light"):
        required.append("agent/AGENTS-轻后端.md")
    if sel.get("database"):
        doc_paths = sel.get("documentation", {})
        required += [doc_paths.get("database", "docs/数据库说明书.md"),
                     doc_paths.get("formulas", "docs/计算公式说明书.md")]
    if sel.get("archetype", "erp-go-vue-pg") == "erp-go-vue-pg":
        required += [f"docs/架构图/{name}" for name in DIAGRAMS]
    for rel in required:
        if not (root / rel).exists():
            fail(f"[必备文件] 缺 {rel}")
    directories = [
        "admin/scripts", "admin/release", "docs/架构图", "docs/PRD及测试用例",
        "docs/项目特化", "docs/旧低代码系统调研记录", "docs/QA手册", "log/反馈沉淀",
        "agent", "log", "scripts", "tests",
    ]
    for rel in directories:
        if not (root / rel).is_dir():
            fail(f"[根目录骨架] 缺目录 {rel}/")


def check_placeholders(root: Path):
    for path in harness_docs(root):
        for no, line in enumerate(read(path).splitlines(), 1):
            if PLACEHOLDER.search(line):
                fail(f"[占位符] {path.relative_to(root)}:{no} {line.strip()[:80]}")


def check_root(root: Path):
    text = read(root / "AGENTS.md")
    heads = headings(text)
    if not heads or "按需加载" not in heads[0]:
        fail("[根 AGENTS] 第一章不是「0. 按需加载」")
    if "docs/架构图/README.md" not in text:
        fail("[根 AGENTS] 未链到 docs/架构图/README.md")
    # §2/§3/§4 完整继承：必须落盘全文文件，禁止摘要冒充
    inherited = root / "agent/AGENTS-继承准则.md"
    if not inherited.exists():
        fail("[完整继承] 缺 agent/AGENTS-继承准则.md（§2/§3/§4 全文）")
    else:
        it = read(inherited)
        for needle, label in [
            ("多 Agent 工作流", "§2 多 Agent"),
            ("全局行为准则", "§3 行为铁律"),
            ("通用编码准则", "§4 编码准则"),
            ("小闭环", "§3.15 小闭环"),
            ("改既有能力", "§3.16 改既有能力先同意"),
            ("先后成果保全", "§3.17 先后成果保全"),
            ("未提交工作区保护", "§3.18 未提交工作区保护"),
            ("排障先本地", "§3.19 排障先本地测通"),
            ("动生产库", "§3.20 动生产库须先本地还原测通"),
            ("updated_at", "§3.21 数据修复禁止改业务更新时间"),
            ("约束结晶", "§3.22 约束结晶"),
            ("删除代码", "§3.23 删除代码谨慎"),
            ("举例", "§3.24 举例≠全集"),
            ("定稿锁", "§3.25 定稿锁"),
            ("客户要求与验收标准硬守", "§3.26 客户要求与验收标准硬守"),
            ("外科手术式改动", "§4.3 手术刀"),
        ]:
            if needle not in it:
                fail(f"[完整继承] AGENTS-继承准则.md 缺少{label}（疑似被缩成摘要）")
    if "AGENTS-继承准则.md" not in text:
        fail("[根 AGENTS] 按需加载/正文未登记 agent/AGENTS-继承准则.md")
    if "0.2" not in text and "完整继承" not in text:
        fail("[根 AGENTS] 缺 §0.2 经验准则完整继承说明")
    if "docs/约束登记表.md" not in text:
        fail("[根 AGENTS] 未登记 docs/约束登记表.md")
    if "docs/QA手册" not in text and "QA手册" not in text:
        fail("[根 AGENTS] 未登记 docs/QA手册")
    for needle, label in [
        ("改既有能力", "改既有能力先同意"),
        ("先后成果", "先后成果保全"),
        ("check-agreed-ui-defaults", "已定案 UI 闸"),
        ("定稿锁", "定稿锁"),
        ("check-sealed-locks", "定稿锁硬闸"),
        ("客户要求与验收标准硬守", "客户要求与验收标准硬守"),
    ]:
        if needle not in text:
            fail(f"[根 AGENTS] 硬约束摘要缺少「{label}」")


def check_project_self_contained(root: Path):
    """关键硬约束须落在仓库内；禁止根/分层 AGENT 把规则外挂为「见 skill xxx」。"""
    paths = [root / "AGENTS.md"] + sorted((root / "agent").glob("AGENTS-*.md"))
    # 只拦「把规则正文外挂 skill」；允许「脚手架来源见 skill scaffold/*.md」这类溯源句
    bad = re.compile(
        r"(?:硬约束|流程族|流程专节|全文|专册).{0,16}(?:见|或)\s*skill|"
        r"见\s*skill\s*`flow-family|"
        r"或\s*skill\s*`flow-family|"
        r"skill\s*`flow-family|"
        r"skill\s*`pitfalls|"
        r"skill\s*`constraint-crystallization|"
        r"skill\s*`test-acceptance|"
        r"举例见 skill living|"
        r"细则见 skill `"
    )
    for path in paths:
        if not path.exists():
            continue
        for no, line in enumerate(read(path).splitlines(), 1):
            if bad.search(line):
                fail(
                    f"[项目内自洽] {path.relative_to(root)}:{no} "
                    f"勿外挂 skill 正文，请写入项目 AGENT/QA 手册：{line.strip()[:72]}"
                )


def check_semantic_anchors(root: Path, sel: dict):
    """语义硬闸锚点：防止专册很厚、项目模板被阉割成空壳。"""
    test = read(root / "agent/AGENTS-测试.md")
    if test:
        for needle, label in [
            ("唯一口径", "测试唯一口径"),
            ("开跑", "开跑权"),
            ("Playwright", "Playwright"),
            ("Chrome", "Chrome"),
            ("0.5", "动作间隔 0.5"),
            ("测试主题", "测试主题"),
            ("断点", "断点双端（视口）"),
            ("步骤断点续测", "已通过落档与步骤断点续测"),
            ("passed", "步骤断点 passed 落档"),
            ("预填", "数据预填"),
            ("整包编译", "整包编译"),
            ("测完即清", "测完即清"),
        ]:
            if needle not in test:
                fail(f"[测试语义] AGENTS-测试.md 缺少「{label}」（疑似被阉割）")
        if "客户要求与验收标准硬守" not in test and "验收只认" not in test:
            fail("[测试语义] AGENTS-测试.md 缺少「客户要求与验收标准硬守」或等价「验收只认」硬句")
    workflow = read(root / "agent/AGENTS-研发流程.md")
    if workflow:
        for needle, label in [
            ("已交付清单", "已交付清单"),
            ("先后成果", "先后成果保全"),
            ("定稿锁", "定稿锁"),
            ("check-sealed-locks", "定稿锁硬闸"),
            ("销解锁须先核对提交", "销解锁须先核对提交"),
            ("客户要求与验收标准硬守", "客户要求与验收标准硬守"),
            ("整包编译", "整包编译"),
            ("排障", "排障本地测通"),
            ("动生产库", "动生产库本地还原测通"),
            ("动前", "动生产库 Excel 动前底账"),
            ("步骤断点续测", "步骤断点续测完成审查"),
        ]:
            if needle not in workflow:
                fail(f"[流程语义] AGENTS-研发流程.md 缺少「{label}」")
    data_agent = root / "agent/AGENTS-数据.md"
    if data_agent.exists():
        data_txt = read(data_agent)
        if data_txt and "updated_at" not in data_txt and "更新时间" not in data_txt:
            fail("[数据语义] AGENTS-数据.md 缺少业务更新时间/`updated_at` 修复禁改硬句（疑似未继承）")
    if sel.get("backend"):
        be = read(root / "agent/AGENTS-后端.md")
        if "整包编译" not in be and "go build ./..." not in be:
            fail("[后端语义] AGENTS-后端.md 缺少整包编译硬闸")
        if be and ("复用" not in be and "唯一源" not in be and "源头" not in be):
            fail("[后端语义] AGENTS-后端.md 缺少函数复用或同源唯一源/源头硬句")
    if (root / "agent/AGENTS-前端.md").exists():
        fe = read(root / "agent/AGENTS-前端.md")
        if "全局基底样式" not in fe and "scrollbar-gutter" not in fe:
            fail("[前端语义] AGENTS-前端.md 缺少全局基底样式")
        if "弹窗三类" not in fe and "公共组件" not in fe:
            fail("[前端语义] AGENTS-前端.md 缺少弹窗三类或公共组件复用硬闸")
        if "复用" not in fe and "低冗余" not in fe:
            fail("[前端语义] AGENTS-前端.md 缺少复用/低冗余硬句")
        if "表头固定" not in fe:
            fail("[前端语义] AGENTS-前端.md 缺少选择器/可滚清单「表头固定」硬句")
    data_agent = read(root / "agent/AGENTS-数据.md")
    if data_agent and "源头同步" not in data_agent and "唯一源" not in data_agent:
        fail("[数据语义] AGENTS-数据.md 缺少源头同步或唯一源硬句")
    # 有旧系统调研目录非空时，研发流程应提调研四段/打开≠完成
    legacy_dir = root / "docs/旧低代码系统调研记录"
    has_legacy = legacy_dir.is_dir() and any(legacy_dir.iterdir())
    if has_legacy and workflow:
        if "四段" not in workflow and "打开成功" not in workflow and "打开≠" not in workflow:
            fail("[调研语义] 已有旧系统调研目录时，研发流程须含四段或「打开成功≠调研完成」类硬句")
    launch = root / "admin/scripts/e2e_launch.py"
    if launch.exists():
        lt = read(launch)
        if "theme" not in lt:
            fail("[E2E] e2e_launch.py 须支持测试主题 theme")
        if "500" not in lt and "STEP_MS" not in lt:
            fail("[E2E] e2e_launch.py 须默认动作间隔约 0.5s")


def check_constraint_register(root: Path):
    """要求固定约束域逐一有明确结论、唯一入口和验证方式。"""
    path = root / "docs/约束登记表.md"
    text = read(path)
    rows = {}
    for line in text.splitlines():
        if not line.startswith("|") or line.startswith("|---"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) >= 5 and cells[0] in CONSTRAINT_DOMAINS:
            if cells[0] in rows:
                fail(f"[约束登记表] 约束域「{cells[0]}」重复登记")
            rows[cells[0]] = cells[1:5]
    for domain in CONSTRAINT_DOMAINS:
        if domain not in rows:
            fail(f"[约束登记表] 缺少约束域「{domain}」")
            continue
        applicability, source, verification, status = rows[domain]
        if not (applicability.startswith("适用") or applicability.startswith("暂缓：")
                or applicability.startswith("不适用：")):
            fail(f"[约束登记表] {domain} 未明确适用性或理由")
        if not source or source.startswith("待项目定案"):
            fail(f"[约束登记表] {domain} 缺唯一规范入口")
        elif "](" not in source:
            fail(f"[约束登记表] {domain} 的唯一规范入口不是可点击链接")
        if not verification or verification.startswith("待项目定案"):
            fail(f"[约束登记表] {domain} 缺验证方式")
        if not (status == "已定案" or status.startswith("暂缓：") or status.startswith("不适用：")):
            fail(f"[约束登记表] {domain} 状态未定案")
        if applicability.startswith("不适用：") and not status.startswith("不适用："):
            fail(f"[约束登记表] {domain} 的不适用状态缺少对应结论")


COMPANION_REQUIRED_NAMES = (
    "arch-jiagou",
    "ponytail",
    "grill-me",
    "grilling",
    "find-skills",
    "karpathy-guidelines",
    "codebase-design",
)


def check_identity_address(root: Path):
    """A1 称呼：SELECTION 须有客户实填；项目 AGENT 不得残留 {{USER_ADDRESS}}。"""
    sel = json.loads(read(root / "SELECTION.json") or "{}")
    address = str((sel.get("identity") or {}).get("address") or "").strip()
    if not address:
        fail("[称呼 A1] SELECTION.json 缺 identity.address（须访谈实填，禁止空）")
    elif address.startswith("<") or "实填" in address or address == "{{USER_ADDRESS}}":
        fail(f"[称呼 A1] identity.address 仍是占位/说明，不是客户实填：{address!r}")
    for rel in ("AGENTS.md", "agent/AGENTS-继承准则.md"):
        text = read(root / rel)
        if "{{USER_ADDRESS}}" in text:
            fail(f"[称呼 A1] {rel} 仍含未替换占位 {{{{USER_ADDRESS}}}}")


def check_engineering_selection(root: Path):
    """选型须明确工程工具、skill 触发条件与研发工作流，不只记录业务技术栈。"""
    sel = json.loads(read(root / "SELECTION.json") or "{}")
    engineering = sel.get("engineering") or {}
    tools = engineering.get("tools") or []
    if not tools:
        fail("[工程选型] SELECTION.json 缺 engineering.tools")
    skills = engineering.get("skills") or {}
    skill_items = (skills.get("required") or []) + (skills.get("conditional") or [])
    if not skill_items:
        fail("[工程选型] SELECTION.json 缺 engineering.skills")
    for item in skill_items:
        if not item.get("name") or not item.get("trigger"):
            fail("[工程选型] 每个 skill 均须登记 name 和 trigger")
    required_names = {
        str(item.get("name") or "").strip()
        for item in (skills.get("required") or [])
        if isinstance(item, dict)
    }
    for name in COMPANION_REQUIRED_NAMES:
        if name not in required_names:
            fail(f"[工程选型] engineering.skills.required 缺默认伴生 {name}（见 companion-skills.md）")
    workflow = engineering.get("agent_workflow") or {}
    for key in ("path", "stages", "review"):
        if not workflow.get(key):
            fail(f"[工程选型] SELECTION.json 缺 engineering.agent_workflow.{key}")


def check_layer_depth(root: Path, sel: dict):
    templates = dict(LAYER_AGENTS)
    if root.joinpath("agent/AGENTS-测试.md").exists() and sel.get("light"):
        templates["agent/AGENTS-测试.md"] = "AGENTS.test-light.md"
    if root.joinpath("agent/AGENTS-前端.md").exists():
        template = "AGENTS.frontend-light.md" if sel.get("light") and not sel.get("frontend") else "AGENTS.frontend.md"
        templates["agent/AGENTS-前端.md"] = template
    for rel, template in templates.items():
        path = root / rel
        if not path.exists():
            continue
        have = headings(read(path))
        expected = headings(read(TEMPLATES / template))
        missing = [head for head in expected if head not in have]
        cursor = 0
        out_of_order = False
        for head in expected:
            if head not in have:
                continue
            try:
                cursor = have.index(head, cursor) + 1
            except ValueError:
                out_of_order = True
                break
        if missing:
            for head in missing:
                fail(f"[分层深度] {rel} 缺模板章节「{head}」")
        elif out_of_order:
            fail(f"[分层深度] {rel} 模板章节顺序异常，应遵循 {template}")


def scaffold_pairs(sel: dict):
    """(项目内代码目录, overlay 名, 登记该目录的 AGENT) 列表，按 SELECTION 开启的端生成。"""
    pairs = []
    if sel.get("frontend"):
        pairs.append((sel["frontend"]["dir"], "vue3", "agent/AGENTS-前端.md"))
    if sel.get("backend"):
        pairs.append((sel["backend"]["dir"], "goframe", "agent/AGENTS-后端.md"))
        sidecar = sel["backend"].get("sidecar")
        if sidecar:
            pairs.append((sidecar["dir"], "python-sidecar", "agent/AGENTS-侧车.md"))
            pairs.append((sel["backend"]["dir"], "goframe-sidecar", "agent/AGENTS-侧车.md"))
    if sel.get("light"):
        pairs.append((sel["light"]["dir"], "light-python", "agent/AGENTS-轻后端.md"))
    return pairs


def check_scaffold_dirs(root: Path, sel: dict):
    for code_dir, stack, agent in scaffold_pairs(sel):
        code_root = root / code_dir
        if not code_root.exists():
            fail(f"[脚手架] {code_dir}/ 不存在：先跑 scaffold/init.py")
            continue
        agent_text = read(root / agent)
        for src in sorted((OVERLAY / stack).rglob("*")):
            rel = src.relative_to(OVERLAY / stack)
            if not src.is_dir() or SKIP_DIR_PARTS & set(rel.parts):
                continue
            if not (code_root / rel).is_dir():
                fail(f"[脚手架] 增量目录 {code_dir}/{rel}/ 在项目中不存在")
            if f"{rel.name}/" not in agent_text:
                fail(f"[脚手架] 增量目录 {rel}/ 未在 {agent} 登记")


def check_diagrams(root: Path):
    diagram_dir = root / "docs/架构图"
    for path in sorted(diagram_dir.glob("*.md")):
        lines = read(path).splitlines()
        for i, line in enumerate(lines):
            if line.strip() == "```mermaid":
                first = lines[i + 1].strip() if i + 1 < len(lines) else ""
                if not first.startswith(MERMAID_TYPES):
                    fail(f"[架构图] {path.name}:{i + 2} Mermaid 首行不是合法图类型：{first[:40]}")
    index = read(diagram_dir / "README.md")
    for name in DIAGRAMS:
        rows = [line for line in index.splitlines() if name in line and line.startswith("|")]
        if rows and not any(status in rows[0] for status in STATUSES):
            fail(f"[架构图] 索引中 {name} 未标状态（{' / '.join(STATUSES)}）")


def mermaid_blocks(root: Path):
    """收集架构图目录下所有 Mermaid 围栏：(文件名, 起始行号, 代码)。"""
    blocks = []
    for path in sorted((root / "docs/架构图").glob("*.md")):
        lines = read(path).splitlines()
        i = 0
        while i < len(lines):
            if lines[i].strip() == "```mermaid":
                start = i + 2
                body = []
                i += 1
                while i < len(lines) and lines[i].strip() != "```":
                    body.append(lines[i])
                    i += 1
                blocks.append((path.name, start, "\n".join(body)))
            i += 1
    return blocks


def ensure_mermaid() -> Path:
    """确保本机缓存有 mermaid.min.js；没有就 npm pack 下载，只取 dist/mermaid.min.js 一个文件。"""
    if MERMAID_CACHE.exists():
        return MERMAID_CACHE
    MERMAID_CACHE.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        result = subprocess.run(["npm", "pack", f"mermaid@{MERMAID_VERSION}", "--registry", NPM_MIRROR, "--silent"],
                                cwd=tmp, capture_output=True, text=True)
        if result.returncode != 0:
            sys.exit(f"下载 mermaid 失败：{result.stderr.strip()}")
        with tarfile.open(Path(tmp) / f"mermaid-{MERMAID_VERSION}.tgz") as tar:
            member = tar.extractfile("package/dist/mermaid.min.js")
            MERMAID_CACHE.write_bytes(member.read())
    return MERMAID_CACHE


def check_mermaid_render(root: Path):
    """在无头浏览器里用真实 mermaid 逐块渲染；渲染失败即判该图不合格。"""
    from playwright.sync_api import sync_playwright

    blocks = mermaid_blocks(root)
    if not blocks:
        return
    script = ensure_mermaid()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome", headless=True)
        page = browser.new_page()
        page.set_content("<html><body></body></html>")
        page.add_script_tag(path=str(script))
        page.evaluate("mermaid.initialize({ startOnLoad: false })")
        for no, (name, line, code) in enumerate(blocks):
            error = page.evaluate("""async ([id, code]) => {
                try { await mermaid.render(id, code); return null }
                catch (e) { return String(e && e.message || e).split('\\n').slice(0, 3).join(' ') }
            }""", [f"m{no}", code])
            if error:
                fail(f"[架构图渲染] {name}:{line} {error[:160]}")
        browser.close()
    print(f"Mermaid 渲染检查：{len(blocks)} 块")


def check_links(root: Path):
    link = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
    for path in harness_docs(root):
        for target in link.findall(read(path)):
            if re.match(r"^[a-z]+:", target):
                continue
            if not (path.parent / target).exists():
                fail(f"[链接] {path.relative_to(root)} → {target} 不存在")


def main():
    parser = argparse.ArgumentParser(description="harness 机器自检")
    parser.add_argument("--target", required=True)
    parser.add_argument("--selection", help="默认读 <target>/SELECTION.json")
    parser.add_argument("--docs-only", action="store_true", help="只查文档，不查代码目录（如 skill 内的 dry-run 样例）")
    parser.add_argument("--render", action="store_true", help="用真实 mermaid 渲染架构图（需 npm 与本机 Chrome）")
    args = parser.parse_args()

    root = Path(args.target).resolve()
    sel_path = Path(args.selection) if args.selection else root / "SELECTION.json"
    sel = json.loads(read(sel_path) or "{}")

    check_required(root, sel)
    check_placeholders(root)
    check_root(root)
    check_project_self_contained(root)
    check_semantic_anchors(root, sel)
    check_constraint_register(root)
    check_identity_address(root)
    check_engineering_selection(root)
    check_layer_depth(root, sel)
    if not args.docs_only:
        check_scaffold_dirs(root, sel)
    check_diagrams(root)
    if args.render:
        check_mermaid_render(root)
    check_links(root)

    if failures:
        print(f"harness 自检不通过（{len(failures)} 项）：")
        print("\n".join(f"- {msg}" for msg in failures))
        sys.exit(1)
    print("harness 自检通过")


if __name__ == "__main__":
    main()
