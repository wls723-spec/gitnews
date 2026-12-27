#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
render_fallback_thumbs_dec28.py
Render bespoke 1376x768 hand-drawn SVG + Rough.js editorial illustrations
for Blood Browser and Dubias via Chromium and save as high-quality JPEGs.
"""
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

REPO_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = REPO_ROOT / "assets" / "images"
ROUGH_JS = (REPO_ROOT / "assets" / "libs" / "rough.min.js").read_text(encoding="utf-8")

BLOOD_HTML = """<!DOCTYPE html>
<html>
<head><meta charset="utf-8">
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body {
    width: 1376px; height: 768px; overflow: hidden;
    background: radial-gradient(circle at 68% 42%, #fffdf8 0%, #f5efe2 62%, #e8decb 100%);
  }
  svg { width: 1376px; height: 768px; display: block; }
</style>
</head>
<body>
<svg id="scene" viewBox="0 0 1376 768" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="crimsonWash" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#dc2626" stop-opacity="0.24"/>
      <stop offset="65%" stop-color="#f59e0b" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#dc2626" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="slateWash" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#334155" stop-opacity="0.28"/>
      <stop offset="70%" stop-color="#475569" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#334155" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="falconBody" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ef4444"/>
      <stop offset="55%" stop-color="#b91c1c"/>
      <stop offset="100%" stop-color="#7f1d1d"/>
    </linearGradient>
    <linearGradient id="falconWing" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#fecaca"/>
      <stop offset="100%" stop-color="#dc2626"/>
    </linearGradient>
  </defs>

  <g stroke="#cbd5e1" stroke-width="1" opacity="0.45">
    <line x1="0" y1="128" x2="1376" y2="128"/>
    <line x1="0" y1="256" x2="1376" y2="256"/>
    <line x1="0" y1="384" x2="1376" y2="384"/>
    <line x1="0" y1="512" x2="1376" y2="512"/>
    <line x1="0" y1="640" x2="1376" y2="640"/>
    <line x1="172" y1="0" x2="172" y2="768"/>
    <line x1="344" y1="0" x2="344" y2="768"/>
    <line x1="516" y1="0" x2="516" y2="768"/>
    <line x1="688" y1="0" x2="688" y2="768"/>
    <line x1="860" y1="0" x2="860" y2="768"/>
    <line x1="1032" y1="0" x2="1032" y2="768"/>
    <line x1="1204" y1="0" x2="1204" y2="768"/>
  </g>

  <ellipse cx="360" cy="490" rx="340" ry="230" fill="url(#slateWash)"/>
  <ellipse cx="970" cy="295" rx="360" ry="240" fill="url(#crimsonWash)"/>

  <g id="rough-target"></g>

  <!-- Trajectory arcs -->
  <g stroke="#dc2626" stroke-width="3" stroke-dasharray="12 8" opacity="0.75" fill="none">
    <path d="M 380 510 Q 650 385 1030 235"/>
    <path d="M 430 545 Q 680 430 1005 280" stroke="#f59e0b" stroke-width="2.2"/>
  </g>

  <!-- Razor-sharp crimson origami falcon -->
  <g transform="translate(895, 225) rotate(-14) scale(1.18)">
    <polygon points="30,15 -95,-75 15,-25" fill="#991b1b" stroke="#1e293b" stroke-width="3" stroke-linejoin="round"/>
    <polygon points="-110,45 145,-10 35,45" fill="url(#falconBody)" stroke="#1e293b" stroke-width="3.5" stroke-linejoin="round"/>
    <polygon points="-45,25 -135,-55 65,5" fill="url(#falconWing)" stroke="#1e293b" stroke-width="3.5" stroke-linejoin="round"/>
    <polygon points="-110,45 -165,65 -85,15" fill="#7f1d1d" stroke="#1e293b" stroke-width="3" stroke-linejoin="round"/>
    <polygon points="15,12 75,-2 35,28" fill="#fef08a" stroke="#1e293b" stroke-width="2.5"/>
  </g>
</svg>
<script>
/*ROUGH_PLACEHOLDER*/
const svg = document.getElementById('scene');
const rc = rough.svg(svg);
const g = document.getElementById('rough-target');

// Heavy sunken bloated mechanical Chromium hull (left)
g.appendChild(rc.ellipse(340, 505, 450, 240, {
  fill: 'rgba(100,116,139,0.28)', fillStyle: 'cross-hatch', hachureGap: 7,
  stroke: '#1e293b', strokeWidth: 3.4, roughness: 2.1
}));
// Smokestacks / heavy boiler cylinders
g.appendChild(rc.rectangle(205, 315, 44, 105, {
  fill: 'rgba(71,85,105,0.45)', fillStyle: 'hachure', stroke: '#1e293b', strokeWidth: 2.8, roughness: 1.8
}));
g.appendChild(rc.rectangle(270, 290, 52, 125, {
  fill: 'rgba(180,83,9,0.32)', fillStyle: 'hachure', stroke: '#1e293b', strokeWidth: 2.8, roughness: 1.8
}));
// Heavy cog rings
[ [245, 500, 120], [395, 525, 92], [490, 480, 56] ].forEach(([cx, cy, d]) => {
  g.appendChild(rc.circle(cx, cy, d, {
    fill: 'rgba(148,163,184,0.32)', fillStyle: 'zigzag', hachureGap: 7,
    stroke: '#334155', strokeWidth: 2.8, roughness: 1.9
  }));
});
// Anchor chain sinking down
for (let c = 0; c < 6; c++) {
  g.appendChild(rc.ellipse(150 - c * 10, 545 + c * 28, 28, 18, {
    stroke: '#334155', strokeWidth: 2.8, roughness: 1.6
  }));
}

// Crisp floating web page cards (right)
const cards = [
  [775, 130, 170, 210],
  [970, 90, 180, 225],
  [1110, 240, 175, 215],
  [875, 380, 190, 200]
];
cards.forEach(([x, y, w, h], i) => {
  g.appendChild(rc.rectangle(x, y, w, h, {
    fill: i % 2 === 0 ? 'rgba(255,255,255,0.82)' : 'rgba(254,243,199,0.65)',
    fillStyle: 'solid',
    stroke: '#1e293b', strokeWidth: 2.4, roughness: 1.3
  }));
  g.appendChild(rc.line(x + 14, y + 34, x + w - 14, y + 34, {
    stroke: '#dc2626', strokeWidth: 2.6, roughness: 1.1
  }));
  for (let row = 0; row < 4; row++) {
    g.appendChild(rc.line(x + 16, y + 64 + row * 28, x + w - 28 - (row % 2) * 35, y + 64 + row * 28, {
      stroke: '#64748b', strokeWidth: 2.1, roughness: 1.2
    }));
  }
});

// Waterline ripples
for (let k = 0; k < 5; k++) {
  g.appendChild(rc.line(75 + k * 42, 628 + (k % 2) * 14, 600 - k * 25, 628 + (k % 2) * 14, {
    stroke: '#475569', strokeWidth: 2, roughness: 2.2
  }));
}
</script>
</body>
</html>
""".replace("/*ROUGH_PLACEHOLDER*/", ROUGH_JS)

DUBIAS_HTML = """<!DOCTYPE html>
<html>
<head><meta charset="utf-8">
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body {
    width: 1376px; height: 768px; overflow: hidden;
    background: radial-gradient(circle at 38% 45%, #fffdf8 0%, #f4efe3 64%, #e9e0ce 100%);
  }
  svg { width: 1376px; height: 768px; display: block; }
</style>
</head>
<body>
<svg id="scene" viewBox="0 0 1376 768" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="indigoWash" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#3730a3" stop-opacity="0.22"/>
      <stop offset="70%" stop-color="#6366f1" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#3730a3" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="amberWash" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#f59e0b" stop-opacity="0.28"/>
      <stop offset="65%" stop-color="#fbbf24" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#f59e0b" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="prismGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e0e7ff" stop-opacity="0.9"/>
      <stop offset="50%" stop-color="#fef3c7" stop-opacity="0.78"/>
      <stop offset="100%" stop-color="#c7d2fe" stop-opacity="0.9"/>
    </linearGradient>
  </defs>

  <g stroke="#cbd5e1" stroke-width="1" opacity="0.45">
    <line x1="0" y1="128" x2="1376" y2="128"/>
    <line x1="0" y1="256" x2="1376" y2="256"/>
    <line x1="0" y1="384" x2="1376" y2="384"/>
    <line x1="0" y1="512" x2="1376" y2="512"/>
    <line x1="0" y1="640" x2="1376" y2="640"/>
    <line x1="172" y1="0" x2="172" y2="768"/>
    <line x1="344" y1="0" x2="344" y2="768"/>
    <line x1="516" y1="0" x2="516" y2="768"/>
    <line x1="688" y1="0" x2="688" y2="768"/>
    <line x1="860" y1="0" x2="860" y2="768"/>
    <line x1="1032" y1="0" x2="1032" y2="768"/>
    <line x1="1204" y1="0" x2="1204" y2="768"/>
  </g>

  <ellipse cx="260" cy="390" rx="280" ry="250" fill="url(#indigoWash)"/>
  <ellipse cx="980" cy="380" rx="340" ry="250" fill="url(#amberWash)"/>

  <g id="rough-target"></g>

  <!-- Spectral waveform ribbons -->
  <g fill="none" stroke-linecap="round">
    <path d="M 705 345 C 830 245, 930 165, 1280 205" stroke="#4f46e5" stroke-width="5" opacity="0.86"/>
    <path d="M 705 370 C 845 320, 955 295, 1280 325" stroke="#d97706" stroke-width="5.5" opacity="0.92"/>
    <path d="M 705 395 C 835 450, 945 490, 1280 460" stroke="#059669" stroke-width="4.5" opacity="0.84"/>
    <path d="M 705 420 C 850 515, 965 595, 1280 580" stroke="#dc2626" stroke-width="4" opacity="0.8"/>
  </g>

  <!-- Prism glass triangle -->
  <polygon points="560,205 740,385 560,565" fill="url(#prismGrad)" stroke="#1e293b" stroke-width="4" stroke-linejoin="round"/>
  <line x1="560" y1="205" x2="645" y2="385" stroke="#ffffff" stroke-width="3" opacity="0.9"/>
</svg>
<script>
/*ROUGH_PLACEHOLDER*/
const svg = document.getElementById('scene');
const rc = rough.svg(svg);
const g = document.getElementById('rough-target');

// Masked Black-Box API Monolith on the left
g.appendChild(rc.rectangle(105, 195, 225, 365, {
  fill: 'rgba(30,41,59,0.88)', fillStyle: 'cross-hatch', hachureGap: 6,
  stroke: '#0f172a', strokeWidth: 3.5, roughness: 1.7
}));
// Server rack slats inside monolith
for (let r = 0; r < 5; r++) {
  g.appendChild(rc.line(130, 440 + r * 22, 305, 440 + r * 22, {
    stroke: '#94a3b8', strokeWidth: 2, roughness: 1.4
  }));
}
// Theatrical mask / deceptive facade medallion on monolith
g.appendChild(rc.circle(217, 305, 124, {
  fill: '#fef3c7', fillStyle: 'solid',
  stroke: '#1e293b', strokeWidth: 3.2, roughness: 1.5
}));
g.appendChild(rc.arc(217, 315, 64, 38, 0, Math.PI, false, {
  stroke: '#1e293b', strokeWidth: 3, roughness: 1.4
}));
g.appendChild(rc.circle(196, 288, 12, { fill: '#1e293b', fillStyle: 'solid', stroke: '#1e293b' }));
g.appendChild(rc.circle(238, 288, 12, { fill: '#1e293b', fillStyle: 'solid', stroke: '#1e293b' }));

// Stream of glowing integer spheres/dice flowing into prism
const spheres = [
  [368, 355, 24, '#f59e0b'], [415, 398, 20, '#6366f1'], [458, 350, 26, '#fbbf24'],
  [502, 412, 22, '#10b981'], [532, 370, 24, '#ef4444']
];
spheres.forEach(([cx, cy, r, col]) => {
  g.appendChild(rc.circle(cx, cy, r * 2, {
    fill: col, fillStyle: 'solid', stroke: '#1e293b', strokeWidth: 2.4, roughness: 1.3
  }));
});

// Magnifying glass inspecting the prism output
g.appendChild(rc.circle(855, 345, 205, {
  fill: 'rgba(255,255,255,0.30)', fillStyle: 'solid',
  stroke: '#1e293b', strokeWidth: 5.5, roughness: 1.3
}));
g.appendChild(rc.line(932, 422, 1028, 518, {
  stroke: '#1e293b', strokeWidth: 12, roughness: 1.3
}));

// Fingerprint distribution histogram bars on right
const bars = [48, 96, 68, 140, 84, 166, 114, 62, 132, 76, 148, 54];
bars.forEach((h, idx) => {
  const bx = 940 + idx * 28;
  const by = 660 - h;
  g.appendChild(rc.rectangle(bx, by, 19, h, {
    fill: idx % 3 === 0 ? 'rgba(79,70,229,0.68)' : (idx % 3 === 1 ? 'rgba(245,158,11,0.75)' : 'rgba(16,185,129,0.68)'),
    fillStyle: 'solid', stroke: '#1e293b', strokeWidth: 1.8, roughness: 1.3
  }));
});
</script>
</body>
</html>
""".replace("/*ROUGH_PLACEHOLDER*/", ROUGH_JS)

async def render():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for html_src, out_name in [(BLOOD_HTML, "thumb_bloodbrowser_dec28.jpg"), (DUBIAS_HTML, "thumb_dubias_dec28.jpg")]:
            page = await browser.new_page(viewport={"width": 1376, "height": 768})
            page.on("pageerror", lambda err: print("PAGEERROR:", err))
            await page.set_content(html_src)
            await asyncio.sleep(0.5)
            out_path = str(IMAGES_DIR / out_name)
            await page.screenshot(path=out_path, type="jpeg", quality=92)
            print(f"✓ Rendered bespoke editorial illustration: {out_path}")
            await page.close()
        await browser.close()

if __name__ == "__main__":
    asyncio.run(render())
