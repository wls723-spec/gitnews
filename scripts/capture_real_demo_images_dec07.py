#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

REPO_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = REPO_ROOT / "assets" / "images"
IMAGES_DIR.mkdir(parents=True, exist_ok=True)


async def capture_all():
    print("[*] Launching Chromium to capture real software interfaces for 2026-12-07...")
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            device_scale_factor=1.5,
        )

        # 1. RinDig/icm-architect (GitHub repo + README architecture)
        page = await context.new_page()
        try:
            print("  Capturing RinDig/icm-architect...")
            await page.goto("https://github.com/RinDig/icm-architect", wait_until="domcontentloaded", timeout=30000)
            await asyncio.sleep(2.5)
            await page.evaluate("window.scrollTo(0, 220)")
            await asyncio.sleep(0.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_icm_architect.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_icm_architect.png")
        except Exception as e:
            print(f"  ✗ Failed icm-architect: {e}")
        await page.close()

        # 2. debpalash/VoiceStudio (GitHub README VoiceStudio UI showcase or voicestudio.sh)
        page = await context.new_page()
        try:
            print("  Capturing debpalash/VoiceStudio real desktop UI...")
            await page.goto("https://voicestudio.sh", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_voicestudio_dec07.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_voicestudio_dec07.png (voicestudio.sh)")
        except Exception as e:
            print(f"  ! Fallback to GitHub for VoiceStudio: {e}")
            await page.goto("https://github.com/debpalash/VoiceStudio", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            img = page.locator("img[alt*='tour of the app'], img[alt*='Voice cloning']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 30)})")
                    await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_voicestudio_dec07.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_voicestudio_dec07.png (GitHub)")
        await page.close()

        # 3. Infisical/infisical (GitHub README dashboard screenshot or infisical.com)
        page = await context.new_page()
        try:
            print("  Capturing Infisical/infisical dashboard...")
            await page.goto("https://github.com/Infisical/infisical", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            img = page.locator("img[alt*='Infisical secrets management dashboard']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 30)})")
                    await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_infisical.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_infisical.png")
        except Exception as e:
            print(f"  ! Fallback to infisical.com: {e}")
            await page.goto("https://infisical.com", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_infisical.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
        await page.close()

        # 4. nextlevelbuilder/ui-ux-pro-max-skill (uupm.cc)
        page = await context.new_page()
        try:
            print("  Capturing https://www.uupm.cc/...")
            await page.goto("https://www.uupm.cc/", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_ui_ux_pro_max.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_ui_ux_pro_max.png")
        except Exception as e:
            print(f"  ! Fallback to GitHub for ui-ux-pro-max-skill: {e}")
            await page.goto("https://github.com/nextlevelbuilder/ui-ux-pro-max-skill", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            img = page.locator("img[alt='UI UX Pro Max']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 30)})")
                    await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_ui_ux_pro_max.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_ui_ux_pro_max.png (GitHub)")
        await page.close()

        # 5. unslothai/unsloth (GitHub README Unsloth Desktop UI)
        page = await context.new_page()
        try:
            print("  Capturing unslothai/unsloth Desktop UI...")
            await page.goto("https://github.com/unslothai/unsloth", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            img = page.locator("img[alt='unsloth desktop']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 30)})")
                    await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_unsloth.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_unsloth.png")
        except Exception as e:
            print(f"  ! Fallback to unsloth.ai: {e}")
            await page.goto("https://unsloth.ai/docs/desktop", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_unsloth.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
        await page.close()

        await browser.close()
    print("[✓] All 2026-12-07 real software demo captures completed.")


if __name__ == "__main__":
    asyncio.run(capture_all())
