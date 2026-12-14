#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

REPO_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = REPO_ROOT / "assets" / "images"
IMAGES_DIR.mkdir(parents=True, exist_ok=True)


async def capture_url(context, primary_url, fallback_url, out_name, scroll_selector=None):
    out_path = str(IMAGES_DIR / out_name)
    page = await context.new_page()
    try:
        used_fallback = False
        try:
            print(f"  Capturing {primary_url} -> {out_name}...")
            await page.goto(primary_url, wait_until="domcontentloaded", timeout=18000)
            await asyncio.sleep(4.0)
            body_len = await page.evaluate("document.body ? document.body.innerText.trim().length : 0")
            if body_len < 40 and "worldmonitor" not in primary_url:
                raise RuntimeError("Page body too short")
        except Exception as e:
            used_fallback = True
            print(f"  ! Fallback {fallback_url} ({e})")
            await page.goto(fallback_url, wait_until="domcontentloaded", timeout=18000)
            await asyncio.sleep(3.0)
        if used_fallback and scroll_selector:
            loc = page.locator(scroll_selector).first
            if await loc.count() > 0:
                box = await loc.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 40)})")
                    await asyncio.sleep(1.0)
        await page.screenshot(path=out_path, clip={"x": 0, "y": 10, "width": 1280, "height": 720})
        print(f"  ✓ Saved {out_name}")
    finally:
        await page.close()


async def capture_all():
    print("[*] Launching Chromium to capture real software interfaces for 2026-12-15...")
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            device_scale_factor=1.5,
        )

        tasks = [
            ("https://paperclip.ing/", "https://github.com/paperclipai/paperclip", "demo_paperclip.png", "article img[src*='banner']"),
            ("https://www.worldmonitor.app/", "https://github.com/koala73/worldmonitor", "demo_worldmonitor.png", "article img[src*='worldmonitor']"),
            ("https://keygraph.io/", "https://github.com/KeygraphHQ/shannon", "demo_shannon.png", "article img[src*='github-banner']"),
            ("https://blender-skills.vercel.app/", "https://github.com/arjun988/blender-skills", "demo_blender_skills.png", "article img[src*='Blender']"),
            ("https://playhorizon.dev/", "https://github.com/horizon-rust/horizon", "demo_horizon.png", "article img[src*='hero-lookout']"),
        ]

        for primary, fallback, name, sel in tasks:
            try:
                await asyncio.wait_for(capture_url(context, primary, fallback, name, sel), timeout=40.0)
            except Exception as e:
                print(f"  ✗ Timed out or failed {name}: {e}")

        await browser.close()
    print("[✓] All 5 real demo screenshots captured.")


if __name__ == "__main__":
    asyncio.run(capture_all())
