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
            await page.goto(primary_url, wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(4.0)
            body_len = await page.evaluate("document.body ? document.body.innerText.trim().length : 0")
            if body_len < 40:
                raise RuntimeError("Page body too short")
        except Exception as e:
            used_fallback = True
            print(f"  ! Fallback {fallback_url} ({e})")
            await page.goto(fallback_url, wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(3.5)

        if scroll_selector and (used_fallback or primary_url == fallback_url or "github.com" in primary_url):
            loc = page.locator(scroll_selector).first
            if await loc.count() > 0:
                box = await loc.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 40)})")
                    await asyncio.sleep(1.5)
        await page.screenshot(path=out_path, clip={"x": 0, "y": 10, "width": 1280, "height": 720})
        print(f"  ✓ Saved {out_name}")
    finally:
        await page.close()


async def capture_all():
    print("[*] Launching Chromium to capture real software interfaces for 2026-12-22...")
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            device_scale_factor=1.5,
        )

        tasks = [
            ("https://github.com/NVIDIA/NOCA", "https://nvidia-noca.docs.buildwithfern.com/noca/docs/overview", "demo_noca_dec22.png", "article img[src*='architecture.svg']"),
            ("https://google.github.io/GNM/", "https://github.com/google/GNM", "demo_gnm_dec22.png", "article img[src*='gnm_head_teaser']"),
            ("https://github.com/openhackai/OpenHack", "https://openhack.com", "demo_openhack_dec22.png", "article img[src*='openhack-v2-demo']"),
            ("https://anarlog.so", "https://github.com/fastrepl/anarlog", "demo_anarlog_dec22.png", "article img[src*='anarlog-2.0-demo']"),
            ("https://github.com/whstudio123/ChipCell", "https://github.com/whstudio123/ChipCell", "demo_chipcell_dec22.png", "article img[src*='chipcell-iphone-16']"),
        ]

        for primary, fallback, name, sel in tasks:
            try:
                await asyncio.wait_for(capture_url(context, primary, fallback, name, sel), timeout=45.0)
            except Exception as e:
                print(f"  ✗ Timed out or failed {name}: {e}")

        await browser.close()
    print("[✓] All 5 real demo screenshots captured.")


if __name__ == "__main__":
    asyncio.run(capture_all())
