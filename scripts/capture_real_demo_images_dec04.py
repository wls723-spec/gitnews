#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

REPO_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = REPO_ROOT / "assets" / "images"
IMAGES_DIR.mkdir(parents=True, exist_ok=True)


async def capture_all():
    print("[*] Launching Chromium to capture real software interfaces for 2026-12-04...")
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            device_scale_factor=1.5,
        )

        # 1. MiniMax-M4 (official research blog or GitHub repo)
        page = await context.new_page()
        try:
            print("  Capturing MiniMax-M4...")
            await page.goto("https://www.minimax.io/blog/m4", wait_until="networkidle", timeout=20000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_minimax_m4.png"),
                clip={"x": 0, "y": 80, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_minimax_m4.png")
        except Exception as e:
            print(f"  ! Blog fallback to GitHub for MiniMax-M4: {e}")
            await page.goto("https://github.com/MiniMax-AI/MiniMax-M4", wait_until="networkidle", timeout=20000)
            await asyncio.sleep(1.0)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_minimax_m4.png"),
                clip={"x": 0, "y": 120, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_minimax_m4.png (GitHub)")
        await page.close()

        # 2. Prelude 9B (OpenEuroLLM official announcement / evals)
        page = await context.new_page()
        try:
            print("  Capturing OpenEuroLLM Prelude 9B...")
            await page.goto("https://openeurollm.eu/blog/prelude-announcement", wait_until="networkidle", timeout=20000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_prelude_9b.png"),
                clip={"x": 0, "y": 60, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_prelude_9b.png")
        except Exception as e:
            print(f"  ✗ Failed Prelude 9B: {e}")
        await page.close()

        # 3. Laravel Go (GitHub repository + README)
        page = await context.new_page()
        try:
            print("  Capturing laravel/go...")
            await page.goto("https://laravel.com/blog/introducing-laravel-for-go", wait_until="networkidle", timeout=20000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_laravel_go.png"),
                clip={"x": 0, "y": 80, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_laravel_go.png")
        except Exception as e:
            print(f"  ! Fallback to GitHub for laravel/go: {e}")
            await page.goto("https://github.com/laravel/go", wait_until="networkidle", timeout=20000)
            await asyncio.sleep(1.0)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_laravel_go.png"),
                clip={"x": 0, "y": 140, "width": 1280, "height": 720},
            )
        await page.close()

        # 4. misa77 (GitHub repo + Silesia decode vs ratio chart / benchmark table)
        page = await context.new_page()
        try:
            print("  Capturing welcome-to-the-sunny-side/misa77...")
            await page.goto("https://github.com/welcome-to-the-sunny-side/misa77", wait_until="networkidle", timeout=20000)
            await asyncio.sleep(1.5)
            readme = page.locator("article.markdown-body")
            if await readme.count() > 0:
                box = await readme.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 20)})")
                    await asyncio.sleep(0.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_misa77.png"),
                clip={"x": 0, "y": 80, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_misa77.png")
        except Exception as e:
            print(f"  ✗ Failed misa77: {e}")
        await page.close()

        # 5. Lyra-326M (GitHub repo / Hugging Face card)
        page = await context.new_page()
        try:
            print("  Capturing luka0x12/Lyra...")
            await page.goto("https://github.com/luka0x12/Lyra", wait_until="networkidle", timeout=20000)
            await asyncio.sleep(1.5)
            readme = page.locator("article.markdown-body")
            if await readme.count() > 0:
                box = await readme.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 20)})")
                    await asyncio.sleep(0.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_lyra_326m.png"),
                clip={"x": 0, "y": 80, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_lyra_326m.png")
        except Exception as e:
            print(f"  ✗ Failed Lyra: {e}")
        await page.close()

        await browser.close()
    print("[✓] All 2026-12-04 real software demo captures completed.")


if __name__ == "__main__":
    asyncio.run(capture_all())
