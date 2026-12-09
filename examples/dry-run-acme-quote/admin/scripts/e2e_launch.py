#!/usr/bin/env python3
"""
浏览器验收统一启动入口：所有 E2E / 闭环脚本都从这里拿浏览器，禁止脚本各自 launch。

默认：有头、本机 Chrome、窗口最大化、每步间隔 STEP_MS 毫秒、测试主题可见。
用法：
    from e2e_launch import open_page
    with open_page("http://127.0.0.1:5173", theme="问候主路径") as page:
        page.get_by_text("问候示例").click()
"""
from __future__ import annotations

import os
from contextlib import contextmanager

from playwright.sync_api import sync_playwright

STEP_MS = 800
# 窄屏断点与前端 AGENT / tokens 对齐（验收双端时用）
PHONE_BP_PX = 768


def _inject_theme(page, theme: str) -> None:
    """在内容区左下角挂主题短标签；跨导航仍在、不挡点击。"""
    label = (theme or "").strip() or "未命名主题"
    page.evaluate(
        """(text) => {
          let el = document.getElementById('arch-e2e-theme');
          if (!el) {
            el = document.createElement('div');
            el.id = 'arch-e2e-theme';
            el.setAttribute('data-e2e-theme', '1');
            Object.assign(el.style, {
              position: 'fixed', left: '8px', bottom: '8px', zIndex: '2147483647',
              maxWidth: '200px', padding: '6px 10px', borderRadius: '4px',
              background: '#1664ff', color: '#fff', fontSize: '12px', lineHeight: '1.3',
              pointerEvents: 'none', boxShadow: '0 1px 4px rgba(0,0,0,.2)',
              wordBreak: 'break-word',
            });
            document.documentElement.appendChild(el);
          }
          el.textContent = text;
        }""",
        label,
    )


@contextmanager
def open_page(
    url: str,
    *,
    theme: str = "",
    headless: bool = False,
    step_ms: int = STEP_MS,
    viewport: dict | None = None,
):
    """
    打开浏览器并进入 url。
    theme: 本次测试主题（硬）；空则打「未命名主题」并仍注入标签。
    viewport: 默认最大化无固定视口；窄屏验收可传 {"width": 390, "height": 844} 等。
    """
    theme = theme or os.environ.get("E2E_THEME", "")
    print(f"[e2e] 测试主题：{theme or '未命名主题'}  interval={step_ms}ms", flush=True)
    with sync_playwright() as pw:
        launch_args = ["--start-maximized"]
        browser = pw.chromium.launch(
            channel="chrome",
            headless=headless,
            slow_mo=step_ms,
            args=launch_args,
        )
        if viewport:
            context = browser.new_context(viewport=viewport)
        else:
            context = browser.new_context(no_viewport=True)
        # 避免系统打印框卡住验收
        context.add_init_script("window.print = () => {};")
        page = context.new_page()
        page.goto(url)
        _inject_theme(page, theme)
        page.on("framenavigated", lambda _: _inject_theme(page, theme))
        try:
            yield page
        finally:
            browser.close()


def phone_viewport() -> dict:
    """窄屏验收用视口（宽约手机；断点对齐 PHONE_BP_PX）。"""
    return {"width": min(390, PHONE_BP_PX - 1), "height": 844}
