"""Build the five NTPC report backgrounds for import through Power BI Desktop."""

from __future__ import annotations

import argparse
import io
import json
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


PAGE_BG = (8, 23, 42)
PANEL = (248, 250, 253)
PANEL_EDGE = (202, 218, 232)
ACCENTS = [(11, 61, 145), (0, 166, 166), (242, 165, 65), (35, 149, 107), (47, 143, 229)]


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = (
        ["C:/Windows/Fonts/seguisb.ttf", "C:/Windows/Fonts/segoeuib.ttf"]
        if bold
        else ["C:/Windows/Fonts/segoeui.ttf"]
    )
    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            pass
    return ImageFont.load_default()


def rgba(color: tuple[int, int, int], alpha: int) -> tuple[int, int, int, int]:
    return color[0], color[1], color[2], alpha


def rounded_panel(
    image: Image.Image,
    box: tuple[int, int, int, int],
    accent: tuple[int, int, int],
    *,
    radius: int = 16,
    stripe: bool = True,
) -> None:
    x1, y1, x2, y2 = box
    x1, y1 = max(12, x1), max(104, y1)
    x2, y2 = min(1908, x2), min(1036, y2)
    if x2 <= x1 or y2 <= y1:
        return

    shadow = Image.new("RGBA", image.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle((x1, y1 + 5, x2, y2 + 5), radius=radius, fill=(0, 5, 14, 86))
    shadow = shadow.filter(ImageFilter.GaussianBlur(11))
    image.alpha_composite(shadow)

    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((x1, y1, x2, y2), radius=radius, fill=PANEL, outline=PANEL_EDGE, width=2)
    if stripe:
        draw.rounded_rectangle((x1 + 2, y1 + 2, x2 - 2, y1 + 8), radius=6, fill=accent)


def draw_background(page_title: str, page_index: int, visuals: list[dict]) -> bytes:
    image = Image.new("RGBA", (1920, 1080), (*PAGE_BG, 255))

    # Keep the negative space quiet and add a faint, low contrast grid.
    grid = Image.new("RGBA", image.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(grid)
    for x in range(24, 1920, 48):
        gd.line((x, 102, x, 1038), fill=(125, 181, 214, 11), width=1)
    for y in range(120, 1040, 48):
        gd.line((20, y, 1900, y), fill=(125, 181, 214, 9), width=1)
    image.alpha_composite(grid)

    # Deep navy header with a subtle electric-blue sweep and a teal/gold baseline.
    header = Image.new("RGBA", (1920, 100), (0, 0, 0, 0))
    hp = header.load()
    for x in range(1920):
        t = x / 1919
        c0, c1 = (6, 24, 48), (13, 54, 91)
        col = tuple(round(c0[i] * (1 - t) + c1[i] * t) for i in range(3))
        for y in range(100):
            shade = max(0, 7 - y // 16)
            hp[x, y] = (min(col[0] + shade, 255), min(col[1] + shade, 255), min(col[2] + shade, 255), 255)
    image.alpha_composite(header)

    header_pattern = Image.new("RGBA", image.size, (0, 0, 0, 0))
    hd = ImageDraw.Draw(header_pattern)
    for j in range(6):
        x0 = 990 + j * 170
        hd.line((x0, 84, x0 + 160, 12), fill=(92, 184, 217, 21), width=1)
        hd.ellipse((x0 + 154, 8, x0 + 166, 20), fill=(58, 186, 191, 32))
    image.alpha_composite(header_pattern)

    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 96, 1210, 100), fill=(0, 166, 166, 255))
    draw.rectangle((1210, 96, 1680, 100), fill=(47, 143, 229, 255))
    draw.rectangle((1680, 96, 1920, 100), fill=(242, 165, 65, 255))

    # Subtle frames behind navigation and the year selector.
    draw.rounded_rectangle((806, 16, 1558, 80), radius=17, fill=(13, 43, 71, 240), outline=(55, 107, 144, 180), width=1)
    draw.rounded_rectangle((1566, 12, 1894, 82), radius=15, fill=(16, 48, 77, 255), outline=(97, 153, 182, 210), width=1)

    # KPI cards use the exact report visual geometry, with room for their icon tiles.
    kpis = sorted(
        (visual for visual in visuals if visual.get("visualType") == "cardVisual"),
        key=lambda visual: visual["position"]["x"],
    )
    for kpi_index, visual in enumerate(kpis):
        p = visual["position"]
        rounded_panel(
            image,
            (round(p["x"] - 84), round(p["y"] - 8), round(p["x"] + p["width"] + 8), round(p["y"] + p["height"] + 16)),
            ACCENTS[kpi_index % len(ACCENTS)],
        )

    # Chart and data panels are framed from the existing positions; all query-backed
    # visual bounds remain unchanged.
    chart_visuals = sorted(
        (
            visual for visual in visuals
            if visual.get("visualType") not in {"cardVisual", "image", "textbox", "pageNavigator", "slicer"}
        ),
        key=lambda visual: (visual["position"].get("y", 0), visual["position"].get("x", 0)),
    )
    for chart_index, visual in enumerate(chart_visuals):
        p = visual.get("position", {})
        accent = ACCENTS[(page_index + chart_index) % len(ACCENTS)]
        rounded_panel(
            image,
            (round(p["x"] - 8), round(p["y"] - 8), round(p["x"] + p["width"] + 8), round(p["y"] + p["height"] + 8)),
            accent,
        )

    # Large feature images sit on an independent framed card on the transition and fleet pages.
    for visual in visuals:
        if visual.get("visualType") != "image":
            continue
        p = visual.get("position", {})
        if p.get("width", 0) < 100 or p.get("height", 0) < 100:
            continue
        accent = ACCENTS[(page_index + 2) % len(ACCENTS)]
        rounded_panel(
            image,
            (round(p["x"] - 8), round(p["y"] - 8), round(p["x"] + p["width"] + 8), round(p["y"] + p["height"] + 8)),
            accent,
        )

    # A slim provenance footer keeps the dark frame intentional and reinforces source context.
    draw = ImageDraw.Draw(image)
    draw.line((24, 1046, 1896, 1046), fill=(106, 154, 184, 126), width=1)
    draw.text((26, 1055), "NTPC GRID INTELLIGENCE   ·   ANNUAL REPORTS & NSE/BSE FILINGS", font=font(14, True), fill=(205, 221, 236, 255))
    draw.text((1538, 1055), f"PAGE {page_index + 1} / 5   ·   {page_title.upper()}", font=font(13, True), fill=(169, 197, 216, 255))

    out = io.BytesIO()
    image.convert("RGB").save(out, format="PNG", optimize=True)
    return out.getvalue()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pbix", type=Path, required=True)
    parser.add_argument("--out-dir", type=Path, required=True)
    args = parser.parse_args()
    output = args.out_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(args.pbix.resolve()) as archive:
        pages = json.loads(archive.read("Report/definition/pages/pages.json"))["pageOrder"]
        names = archive.namelist()
        for page_index, page_id in enumerate(pages):
            page = json.loads(archive.read(f"Report/definition/pages/{page_id}/page.json"))
            root = f"Report/definition/pages/{page_id}/visuals/"
            visuals = []
            for name in names:
                if name.startswith(root) and name.endswith("/visual.json"):
                    visual = json.loads(archive.read(name))
                    visuals.append({"visualType": visual.get("visual", {}).get("visualType"), "position": visual.get("position", {})})
            asset = output / f"bg_page{page_index + 1}.png"
            asset.write_bytes(draw_background(page["displayName"], page_index, visuals))
            print(f"Created {asset}")


if __name__ == "__main__":
    main()
