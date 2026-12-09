#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

REPO_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = REPO_ROOT / "assets" / "images"
IMAGES_DIR.mkdir(parents=True, exist_ok=True)


async def capture_all():
    print("[*] Launching Chromium to capture real software interfaces for 2026-12-10...")
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            device_scale_factor=1.5,
        )

        # 1. tiann/iDroid (idroid.run or GitHub tiann/iDroid)
        page = await context.new_page()
        try:
            print("  Capturing idroid.run...")
            await page.goto("https://idroid.run/", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            body_len = await page.evaluate("document.body.innerText.trim().length")
            if body_len < 50:
                raise RuntimeError("Empty page on idroid.run")
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_idroid.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_idroid.png (idroid.run)")
        except Exception as e:
            print(f"  ! Fallback to github.com/tiann/iDroid: {e}")
            await page.goto("https://github.com/tiann/iDroid", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            heading = page.locator("h2:has-text('How it works')")
            if await heading.count() > 0:
                box = await heading.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 24)})")
                    await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_idroid.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_idroid.png (GitHub tiann/iDroid)")
        await page.close()

        # 2. hindsightai/hindsight (benchmarks.hindsight.ai or GitHub benchmark chart)
        page = await context.new_page()
        try:
            print("  Capturing hindsightai/hindsight benchmark chart from GitHub...")
            await page.goto("https://github.com/hindsightai/hindsight", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            img = page.locator("img[src*='hindsight-benchmarks']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 40)})")
                    await asyncio.sleep(0.8)
            else:
                await page.goto("https://benchmarks.hindsight.ai/", wait_until="domcontentloaded", timeout=25000)
                await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_hindsight.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_hindsight.png")
        except Exception as e:
            print(f"  ! Fallback to hindsight.ai/oss: {e}")
            await page.goto("https://hindsight.ai/oss", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_hindsight.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_hindsight.png (hindsight.ai/oss)")
        await page.close()

        # 3. PurpleDoubleD/locally-uncensored (real app UI screenshots grid on GitHub)
        page = await context.new_page()
        try:
            print("  Capturing PurpleDoubleD/locally-uncensored app UI screenshots...")
            await page.goto("https://github.com/PurpleDoubleD/locally-uncensored", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(3.0)
            img = page.locator("img[src*='chat_generate_dark']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 45)})")
                    await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_locally_uncensored.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_locally_uncensored.png (GitHub App UI)")
        except Exception as e:
            print(f"  ! Fallback to locallyuncensored.com: {e}")
            await page.goto("https://locallyuncensored.com", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_locally_uncensored.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_locally_uncensored.png (locallyuncensored.com)")
        await page.close()

        # 4. monid-ai/monid (monid.ai/tools live tool catalog)
        page = await context.new_page()
        try:
            print("  Capturing monid.ai/tools...")
            await page.goto("https://monid.ai/tools", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(3.0)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_monid.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_monid.png (monid.ai/tools)")
        except Exception as e:
            print(f"  ! Fallback to GitHub monid-ai/monid: {e}")
            await page.goto("https://github.com/monid-ai/monid", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.evaluate("window.scrollTo(0, 420)")
            await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_monid.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_monid.png (GitHub monid-ai/monid)")
        await page.close()

        # 5. jamiepine/voicebox (GitHub app-screenshot-1.webp or voicebox.sh)
        page = await context.new_page()
        try:
            print("  Capturing jamiepine/voicebox real studio UI screenshot...")
            await page.goto("https://github.com/jamiepine/voicebox", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(3.0)
            img = page.locator("img[alt*='Voicebox App Screenshot']")
            if await img.count() > 0:
                box = await img.first.bounding_box()
                if box:
                    await page.evaluate(f"window.scrollTo(0, {max(0, box['y'] - 25)})")
                    await asyncio.sleep(0.8)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_voicebox.png"),
                clip={"x": 0, "y": 40, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_voicebox.png (GitHub App UI)")
        except Exception as e:
            print(f"  ! Fallback to voicebox.sh: {e}")
            await page.goto("https://voicebox.sh", wait_until="domcontentloaded", timeout=25000)
            await asyncio.sleep(2.5)
            await page.screenshot(
                path=str(IMAGES_DIR / "demo_voicebox.png"),
                clip={"x": 0, "y": 20, "width": 1280, "height": 720},
            )
            print("  ✓ Saved demo_voicebox.png (voicebox.sh)")
        await page.close()

        await browser.close()
    print("[✓] All 2026-12-10 real software demo captures completed.")


if __name__ == "__main__":
    asyncio.run(capture_all())
