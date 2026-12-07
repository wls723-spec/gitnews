#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

REPO_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = REPO_ROOT / "assets" / "images"
IMAGES_DIR.mkdir(parents=True, exist_ok=True)


async def capture_all():
    print("[*] Launching Chromium to capture real software interfaces for 2026-12-08...")
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            device_scale_factor=1.5,
        )

        # 1. magnitudedev/magnitude (magnitude.dev/benchmarks or magnitude.dev or GitHub)
        page = await context.new_page()
        try:
            print("  Capturing magnitude.dev...")
            await page.goto("https://magnitude.dev", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_magnitude.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_magnitude.png (magnitude.dev)")
        except Exception as e:
            print(f"  ! Fallback to GitHub for magnitude: {e}")
            await page.goto("https://github.com/magnitudedev/magnitude", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.0)
            await page.evaluate("window.scrollTo(0, 350)")
            await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_magnitude.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_magnitude.png (GitHub)")
        await page.close()

        # 2. BitterSecurity/Decepticon (decepticon.red or GitHub)
        page = await context.new_page()
        try:
            print("  Capturing decepticon.red...")
            await page.goto("https://decepticon.red", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_decepticon.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_decepticon.png (decepticon.red)")
        except Exception as e:
            print(f"  ! Fallback to GitHub for Decepticon: {e}")
            await page.goto("https://github.com/BitterSecurity/Decepticon", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.0)
            await page.evaluate("window.scrollTo(0, 260)")
            await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_decepticon.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_decepticon.png (GitHub)")
        await page.close()

        # 3. tt-a1i/archify (GitHub README hero or archify.si/gallery.html)
        page = await context.new_page()
        try:
            print("  Capturing archify.si/gallery.html...")
            await page.goto("https://archify.si/gallery.html", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_archify.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_archify.png (archify.si)")
        except Exception as e:
            print(f"  ! Fallback to GitHub for archify: {e}")
            await page.goto("https://github.com/tt-a1i/archify", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.0)
            img = page.locator("img[alt*='Archify']")
            if await img.count() > 1:
                box = await img.nth(1).bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 20)})")
                    await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_archify.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_archify.png (GitHub)")
        await page.close()

        # 4. jesdga95/basalt (GitHub README live frontend UI gif or basalt.jgulfo.com)
        page = await context.new_page()
        try:
            print("  Capturing jesdga95/basalt real web UI...")
            await page.goto("https://github.com/jesdga95/basalt", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            img = page.locator("img[alt*='Basalt web UI']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 30)})")
                    await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_basalt.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_basalt.png (GitHub Web UI)")
        except Exception as e:
            print(f"  ! Fallback to basalt.jgulfo.com: {e}")
            await page.goto("https://basalt.jgulfo.com", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.0)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_basalt.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_basalt.png (basalt.jgulfo.com)")
        await page.close()

        # 5. storytold/photocraft (GitHub README native Rust app screenshot)
        page = await context.new_page()
        try:
            print("  Capturing storytold/photocraft native app screenshot...")
            await page.goto("https://github.com/storytold/photocraft", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            img = page.locator("img[alt*='PhotoCraft editing']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 30)})")
                    await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_photocraft.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_photocraft.png (GitHub App UI)")
        except Exception as e:
            print(f"  ! Fallback to getartcraft.com: {e}")
            await page.goto("https://getartcraft.com/apps/photocraft", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.0)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_photocraft.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_photocraft.png (getartcraft.com)")
        await page.close()

        await browser.close()
    print("[✓] All 2026-12-08 real software demo captures completed.")


if __name__ == "__main__":
    asyncio.run(capture_all())
