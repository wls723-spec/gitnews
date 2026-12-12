#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

REPO_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = REPO_ROOT / "assets" / "images"
IMAGES_DIR.mkdir(parents=True, exist_ok=True)


async def capture_all():
    print("[*] Launching Chromium to capture real software interfaces for 2026-12-13...")
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            device_scale_factor=1.5,
        )

        # 1. Ray-lea/Argus (argustask.com/en/ interactive demo)
        page = await context.new_page()
        try:
            print("  Capturing argustask.com/en/...")
            await page.goto("https://argustask.com/en/", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(3.0)
            demo = page.locator("text=Interface demo")
            if await demo.count() > 0:
                box = await demo.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 20)})")
                    await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_argus.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_argus.png")
        except Exception as e:
            print(f"  ! Fallback GitHub Ray-lea/Argus: {e}")
            await page.goto("https://github.com/Ray-lea/Argus/blob/main/readme/README.en.md", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_argus.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_argus.png (GitHub)")
        await page.close()

        # 2. NousResearch/hermes-agent (hermes-agent.nousresearch.com)
        page = await context.new_page()
        try:
            print("  Capturing hermes-agent.nousresearch.com...")
            await page.goto("https://hermes-agent.nousresearch.com/", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(3.0)
            body_len = await page.evaluate("document.body.innerText.trim().length")
            if body_len < 50:
                raise RuntimeError("hermes-agent site empty")
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_hermes_agent.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_hermes_agent.png")
        except Exception as e:
            print(f"  ! Fallback GitHub NousResearch/hermes-agent: {e}")
            await page.goto("https://github.com/NousResearch/hermes-agent", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_hermes_agent.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_hermes_agent.png (GitHub)")
        await page.close()

        # 3. weave-os/router (weaveos.com/products/router)
        page = await context.new_page()
        try:
            print("  Capturing weaveos.com/products/router...")
            await page.goto("https://weaveos.com/products/router", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(3.0)
            body_len = await page.evaluate("document.body.innerText.trim().length")
            if body_len < 50:
                raise RuntimeError("weaveos site empty")
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_weave_router.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_weave_router.png")
        except Exception as e:
            print(f"  ! Fallback GitHub weave-os/router: {e}")
            await page.goto("https://github.com/weave-os/router", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_weave_router.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_weave_router.png (GitHub)")
        await page.close()

        # 4. CopilotKit/OpenBot (open.bot)
        page = await context.new_page()
        try:
            print("  Capturing open.bot...")
            await page.goto("https://open.bot/", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(3.0)
            body_len = await page.evaluate("document.body.innerText.trim().length")
            if body_len < 50:
                raise RuntimeError("open.bot empty")
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_openbot.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_openbot.png")
        except Exception as e:
            print(f"  ! Fallback GitHub CopilotKit/OpenBot: {e}")
            await page.goto("https://github.com/CopilotKit/OpenBot", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_openbot.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_openbot.png (GitHub)")
        await page.close()

        # 5. abhinavxd/libredesk (demo.libredesk.io or libredesk.io)
        page = await context.new_page()
        try:
            print("  Capturing libredesk.io / demo.libredesk.io...")
            await page.goto("https://libredesk.io/", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(3.0)
            # Scroll slightly to show the live dashboard mockup or hero
            img = page.locator("img[src*='hero'], video, canvas, [class*='mockup']").first
            if await img.count() > 0:
                box = await img.bounding_box()
                if box and box["y"] > 100:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 40)})")
                    await asyncio.sleep(1.2)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_libredesk.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_libredesk.png")
        except Exception as e:
            print(f"  ! Fallback GitHub abhinavxd/libredesk: {e}")
            await page.goto("https://github.com/abhinavxd/libredesk", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_libredesk.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_libredesk.png (GitHub)")
        await page.close()

        await browser.close()
    print("[✓] All 5 real demo screenshots captured.")


if __name__ == "__main__":
    asyncio.run(capture_all())
