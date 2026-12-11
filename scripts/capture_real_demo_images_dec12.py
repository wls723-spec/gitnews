#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

REPO_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = REPO_ROOT / "assets" / "images"
IMAGES_DIR.mkdir(parents=True, exist_ok=True)


async def capture_all():
    print("[*] Launching Chromium to capture real software interfaces for 2026-12-12...")
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            device_scale_factor=1.5,
        )

        # 1. BaaRai/ARTEX
        page = await context.new_page()
        try:
            print("  Capturing BaaRai/ARTEX...")
            await page.goto("https://github.com/BaaRai/ARTEX", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(3.0)
            heading = page.locator("h2:has-text('Screenshots')")
            if await heading.count() > 0:
                box = await heading.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] + 35)})")
                    await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_artex.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_artex.png")
        except Exception as e:
            print(f"  ! Error capturing ARTEX: {e}")
        await page.close()

        # 2. usemoss/moss
        page = await context.new_page()
        try:
            print("  Capturing moss.dev...")
            await page.goto("https://moss.dev/", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(3.0)
            body_len = await page.evaluate("document.body.innerText.trim().length")
            if body_len < 50:
                raise RuntimeError("moss.dev empty")
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_moss.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_moss.png (moss.dev)")
        except Exception as e:
            print(f"  ! Fallback GitHub usemoss/moss: {e}")
            await page.goto("https://github.com/usemoss/moss", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_moss.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_moss.png (GitHub)")
        await page.close()

        # 3. MiniMax-AI/minimax-code
        page = await context.new_page()
        try:
            print("  Capturing MiniMax-AI/minimax-code...")
            await page.goto("https://github.com/MiniMax-AI/minimax-code", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(3.0)
            img = page.locator("img[src*='technical-report-overview']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 30)})")
                    await asyncio.sleep(1.2)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_minimax_code.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_minimax_code.png")
        except Exception as e:
            print(f"  ! Error capturing minimax-code: {e}")
        await page.close()

        # 4. yetone/magpie
        page = await context.new_page()
        try:
            print("  Capturing usemagpie.ai...")
            await page.goto("https://usemagpie.ai/", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(3.0)
            body_len = await page.evaluate("document.body.innerText.trim().length")
            if body_len < 50:
                raise RuntimeError("usemagpie.ai empty")
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_magpie.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_magpie.png (usemagpie.ai)")
        except Exception as e:
            print(f"  ! Fallback GitHub yetone/magpie: {e}")
            await page.goto("https://github.com/yetone/magpie", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            img = page.locator("img[src*='agents-light'], img[src*='masking-light']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 20)})")
                    await asyncio.sleep(1.0)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_magpie.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_magpie.png (GitHub)")
        await page.close()

        # 5. charmbracelet/crush
        page = await context.new_page()
        try:
            print("  Capturing crush.charm.land / charmbracelet/crush...")
            await page.goto("https://github.com/charmbracelet/crush", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(3.0)
            img = page.locator("img[alt='Crush Demo']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 25)})")
                    await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_crush.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_crush.png")
        except Exception as e:
            print(f"  ! Fallback crush.charm.land: {e}")
            await page.goto("https://crush.charm.land/", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_crush.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_crush.png (crush.charm.land)")
        await page.close()

        await browser.close()
    print("[✓] All 5 real demo screenshots captured.")


if __name__ == "__main__":
    asyncio.run(capture_all())
