#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

REPO_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = REPO_ROOT / "assets" / "images"
IMAGES_DIR.mkdir(parents=True, exist_ok=True)


async def capture_all():
    print("[*] Launching Chromium to capture real software interfaces for 2026-12-06...")
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            device_scale_factor=1.5,
        )

        # 1. VoltAgent/awesome-design-md (getdesign.md catalog or preview)
        page = await context.new_page()
        try:
            print("  Capturing getdesign.md...")
            await page.goto("https://getdesign.md", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_awesome_design_md.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_awesome_design_md.png")
        except Exception as e:
            print(f"  ! Fallback to GitHub for awesome-design-md: {e}")
            await page.goto("https://github.com/VoltAgent/awesome-design-md", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_awesome_design_md.png"),
                clip={"x": 0, "y": 120, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_awesome_design_md.png (GitHub)")
        await page.close()

        # 2. mattpocock/skills (skills.sh/mattpocock/skills)
        page = await context.new_page()
        try:
            print("  Capturing skills.sh/mattpocock/skills...")
            await page.goto("https://skills.sh/mattpocock/skills", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_mattpocock_skills.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_mattpocock_skills.png")
        except Exception as e:
            print(f"  ! Fallback to GitHub for mattpocock/skills: {e}")
            await page.goto("https://github.com/mattpocock/skills", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_mattpocock_skills.png"),
                clip={"x": 0, "y": 120, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_mattpocock_skills.png (GitHub)")
        await page.close()

        # 3. thesysdev/openui (openui.com/openui-vs-json or openui.com)
        page = await context.new_page()
        try:
            print("  Capturing www.openui.com/playground...")
            await page.goto("https://www.openui.com/playground", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(2.0)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_openui.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_openui.png")
        except Exception as e:
            print(f"  ! Fallback to openui.com: {e}")
            await page.goto("https://openui.com", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_openui.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
        await page.close()

        # 4. Niko1221/Strata (GitHub README desktop app chat & terminal monitor)
        page = await context.new_page()
        try:
            print("  Capturing Niko1221/Strata UI showcase...")
            await page.goto("https://github.com/Niko1221/Strata", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            img = page.locator("img[alt*='Strata desktop app']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 30)})")
                    await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_strata.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_strata.png")
        except Exception as e:
            print(f"  ✗ Failed Strata: {e}")
        await page.close()

        # 5. Alishahryar1/free-claude-code (GitHub README native browser/admin UI)
        page = await context.new_page()
        try:
            print("  Capturing Alishahryar1/free-claude-code UI showcase...")
            await page.goto("https://github.com/Alishahryar1/free-claude-code", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            img = page.locator("img[alt*='Native Codex browser session'], img[alt*='Free Claude Code Admin UI']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 30)})")
                    await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_free_claude_code.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_free_claude_code.png")
        except Exception as e:
            print(f"  ✗ Failed free-claude-code: {e}")
        await page.close()

        await browser.close()
    print("[✓] All 2026-12-06 real software demo captures completed.")


if __name__ == "__main__":
    asyncio.run(capture_all())
