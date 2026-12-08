#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

REPO_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = REPO_ROOT / "assets" / "images"
IMAGES_DIR.mkdir(parents=True, exist_ok=True)


async def capture_all():
    print("[*] Launching Chromium to capture real software interfaces for 2026-12-09...")
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            device_scale_factor=1.5,
        )

        # 1. flectar/mail (GitHub README desktop screenshot or flectar.com/mail/)
        page = await context.new_page()
        try:
            print("  Capturing flectar/mail real app screenshot from GitHub...")
            await page.goto("https://github.com/flectar/mail", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            img = page.locator("img[alt*='Flectar Mail on macOS']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 24)})")
                    await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_flectar_mail.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_flectar_mail.png (GitHub App UI)")
        except Exception as e:
            print(f"  ! Fallback to flectar.com/mail/ for Flectar Mail: {e}")
            await page.goto("https://flectar.com/mail/", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.0)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_flectar_mail.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_flectar_mail.png (flectar.com/mail/)")
        await page.close()

        # 2. Panniantong/Agent-Reach (GitHub README supported channels table & CLI)
        page = await context.new_page()
        print("  Capturing Panniantong/Agent-Reach GitHub documentation...")
        await page.goto("https://github.com/Panniantong/Agent-Reach/blob/main/docs/README_en.md", wait_until="domcontentloaded", timeout=25000)
        await asyncio.sleep(2.5)
        await page.evaluate("window.scrollTo(0, 460)")
        await asyncio.sleep(0.8)
        await page.screenshot(
            path=str(IMAGES_DIR / "demo_agent_reach.png"),
            clip={"x": 0, "y": 40, "width": 1280, "height": 720},
        )
        print("  ✓ Saved demo_agent_reach.png (GitHub English Docs)")
        await page.close()

        # 3. jackwener/OpenCLI (opencli.info interactive portal or GitHub)
        page = await context.new_page()
        try:
            print("  Capturing opencli.info...")
            await page.goto("https://opencli.info/", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_opencli.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_opencli.png (opencli.info)")
        except Exception as e:
            print(f"  ! Fallback to GitHub for OpenCLI: {e}")
            await page.goto("https://github.com/jackwener/OpenCLI", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.0)
            await page.evaluate("window.scrollTo(0, 380)")
            await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_opencli.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_opencli.png (GitHub)")
        await page.close()

        # 4. ayghri/i-have-adhd (GitHub Before/After comparison table)
        page = await context.new_page()
        print("  Capturing ayghri/i-have-adhd Before/After table...")
        await page.goto("https://github.com/ayghri/i-have-adhd", wait_until="domcontentloaded", timeout=25000)
        await asyncio.sleep(2.5)
        heading = page.locator("h2:has-text('What changes')")
        if await heading.count() > 0:
            box = await heading.first.bounding_box()
            if box:
                await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 24)})")
                await asyncio.sleep(0.8)
        else:
            await page.evaluate("window.scrollTo(0, 560)")
            await asyncio.sleep(0.8)
        await page.screenshot(
            path=str(IMAGES_DIR / "demo_i_have_adhd.png"),
            clip={"x": 0, "y": 40, "width": 1280, "height": 720},
        )
        print("  ✓ Saved demo_i_have_adhd.png (GitHub Before/After)")
        await page.close()

        # 5. langbot-app/LangBot (GitHub live web dashboard screenshot or langbot.app)
        page = await context.new_page()
        try:
            print("  Capturing langbot-app/LangBot live dashboard screenshot...")
            await page.goto("https://github.com/langbot-app/LangBot", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            img = page.locator("img[alt*='LangBot web dashboard']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 30)})")
                    await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_langbot.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_langbot.png (GitHub Dashboard UI)")
        except Exception as e:
            print(f"  ! Fallback to langbot.app for LangBot: {e}")
            await page.goto("https://langbot.app/", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.0)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_langbot.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_langbot.png (langbot.app)")
        await page.close()

        await browser.close()
    print("[✓] All 2026-12-09 real software demo captures completed.")


if __name__ == "__main__":
    asyncio.run(capture_all())
