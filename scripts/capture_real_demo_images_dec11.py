#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

REPO_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = REPO_ROOT / "assets" / "images"
IMAGES_DIR.mkdir(parents=True, exist_ok=True)


async def capture_all():
    print("[*] Launching Chromium to capture real software interfaces for 2026-12-11...")
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            device_scale_factor=1.5,
        )

        # 1. pingdotgg/t3code
        page = await context.new_page()
        try:
            print("  Capturing pingdotgg/t3code...")
            await page.goto("https://github.com/pingdotgg/t3code", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(3.0)
            img = page.locator("img[src*='hero.webp'], img[alt*='T3 Code on desktop']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 24)})")
                    await asyncio.sleep(1.0)
                    await page.screenshot(
                        path=str(IMAGES_DIR / "demo_t3code.png"),
                        clip={"x": 0, "y": 20, "width": 1280, "height": 720},
                    )
                else:
                    raise RuntimeError("No bounding box")
            else:
                await page.goto("https://t3.codes/", wait_until="domcontentloaded", timeout=25000)
                await asyncio.sleep(2.5)
                await page.screenshot(
                    path=str(IMAGES_DIR / "demo_t3code.png"),
                    clip={"x": 0, "y": 20, "width": 1280, "height": 720},
                )
            print("  ✓ Saved demo_t3code.png")
        except Exception as e:
            print(f"  ! Fallback t3.codes: {e}")
            await page.goto("https://t3.codes/", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_t3code.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_t3code.png (t3.codes)")
        await page.close()

        # 2. zed-industries/gpui
        page = await context.new_page()
        try:
            print("  Capturing gpui.rs...")
            await page.goto("https://gpui.rs/", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            body_len = await page.evaluate("document.body.innerText.trim().length")
            if body_len < 50:
                raise RuntimeError("gpui.rs empty")
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_gpui.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_gpui.png (gpui.rs)")
        except Exception as e:
            print(f"  ! Fallback to zed.dev/blog/gpui-own-repository: {e}")
            await page.goto("https://zed.dev/blog/gpui-own-repository", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_gpui.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_gpui.png (zed.dev blog)")
        await page.close()

        # 3. anomalyco/tear
        page = await context.new_page()
        try:
            print("  Capturing anomalyco/tear...")
            await page.goto("https://github.com/anomalyco/tear", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(3.0)
            heading = page.locator("h2:has-text('What you get'), h2:has-text('Quickstart')")
            if await heading.count() > 0:
                box = await heading.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 60)})")
                    await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_tear.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_tear.png")
        except Exception as e:
            print(f"  ! Error capturing tear: {e}")
        await page.close()

        # 4. Graphify-Labs/graphify
        page = await context.new_page()
        try:
            print("  Capturing Graphify-Labs/graphify...")
            await page.goto("https://github.com/Graphify-Labs/graphify", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(3.0)
            img = page.locator("img[src*='graph-hero.png']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 30)})")
                    await asyncio.sleep(1.0)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_graphify.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_graphify.png")
        except Exception as e:
            print(f"  ! Fallback graphify.com: {e}")
            await page.goto("https://graphify.com/", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_graphify.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
        await page.close()

        # 5. mksglu/context-mode
        page = await context.new_page()
        try:
            print("  Capturing mksglu/context-mode...")
            await page.goto("https://github.com/mksglu/context-mode", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(3.0)
            img = page.locator("img[src*='fig-saving'], img[src*='hero-light']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 30)})")
                    await asyncio.sleep(1.0)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_context_mode.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_context_mode.png")
        except Exception as e:
            print(f"  ! Fallback contextmode.ai: {e}")
            await page.goto("https://contextmode.ai/", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_context_mode.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
        await page.close()

        await browser.close()
    print("[✓] All 5 real demo screenshots captured.")


if __name__ == "__main__":
    asyncio.run(capture_all())
