#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

REPO_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = REPO_ROOT / "assets" / "images"
IMAGES_DIR.mkdir(parents=True, exist_ok=True)


async def capture_all():
    print("[*] Launching Chromium to capture real software interfaces for 2026-12-05...")
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            device_scale_factor=1.5,
        )

        # 1. stablyai/orca (orca.dev/bots interactive product view)
        page = await context.new_page()
        try:
            print("  Capturing stablyai/orca...")
            await page.goto("https://orca.dev/bots", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_orca.png"),
                clip={"x": 0, "y": 60, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_orca.png")
        except Exception as e:
            print(f"  ! Fallback to GitHub for orca: {e}")
            await page.goto("https://github.com/stablyai/orca", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_orca.png"),
                clip={"x": 0, "y": 120, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_orca.png (GitHub)")
        await page.close()

        # 2. Qwen4-35B-A3B (Hugging Face model card & benchmark chart)
        page = await context.new_page()
        try:
            print("  Capturing Qwen/Qwen4-35B-A3B...")
            await page.goto("https://huggingface.co/Qwen/Qwen4-35B-A3B", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            bench = page.locator("img[alt*='Benchmark'], h2:has-text('Benchmark Results')")
            if await bench.count() > 0:
                box = await bench.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 40)})")
                    await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_qwen4_35b.png"),
                clip={"x": 0, "y": 60, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_qwen4_35b.png")
        except Exception as e:
            print(f"  ✗ Failed Qwen4: {e}")
        await page.close()

        # 3. Axel Engine / DeepSeek-V4.1-Flash on one RTX 4090
        page = await context.new_page()
        try:
            print("  Capturing Axel Labs DeepSeek-V4.1-Flash RTX 4090...")
            await page.goto("https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_axel_deepseek.png"),
                clip={"x": 0, "y": 60, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_axel_deepseek.png")
        except Exception as e:
            print(f"  ✗ Failed Axel DeepSeek: {e}")
        await page.close()

        # 4. Weavon (Interactive Wasm Playground & Benchmarks)
        page = await context.new_page()
        try:
            print("  Capturing weavon.org...")
            await page.goto("https://weavon.org/benchmarks.html", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_weavon.png"),
                clip={"x": 0, "y": 60, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_weavon.png")
        except Exception as e:
            print(f"  ! Fallback to GitHub for weavon: {e}")
            await page.goto("https://github.com/weavon/weavon", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_weavon.png"),
                clip={"x": 0, "y": 120, "width": 1280, "height": 720},
            )
        await page.close()

        # 5. fframes (fframes.studio or GitHub README)
        page = await context.new_page()
        try:
            print("  Capturing fframes...")
            await page.goto("https://fframes.studio/", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_fframes.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_fframes.png")
        except Exception as e:
            print(f"  ! Fallback to GitHub for fframes: {e}")
            await page.goto("https://github.com/dmtrKovalenko/fframes", wait_until="networkidle", timeout=25000)
            await asyncio.sleep(1.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_fframes.png"),
                clip={"x": 0, "y": 120, "width": 1280, "height": 720},
            )
        await page.close()

        await browser.close()
    print("[✓] All 2026-12-05 real software demo captures completed.")


if __name__ == "__main__":
    asyncio.run(capture_all())
