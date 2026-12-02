"""Read source PNGs; write QA metrics and review composites only.

Usage: python -I validate_skins.py
Outputs live in _template/qa/. No source asset is modified.
"""
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageDraw


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = HERE / "qa"


def main():
    OUT.mkdir(exist_ok=True)
    base = Image.open(HERE / "buddy-base-512.png").convert("RGBA")
    report = {"scope": "Eight numbered category folders; source PNGs read only",
              "required_per_category": 10, "categories": [], "duplicate_files": [],
              "duplicate_pixels": []}
    file_hashes, pixel_hashes = {}, {}
    for folder in sorted(ROOT.glob("[0-9][0-9]-*")):
        if not folder.is_dir():
            continue
        entries, tiles = [], []
        for path in sorted(folder.glob("skin-*-v[0-9][0-9].png")):
            entry = {"file": str(path.relative_to(ROOT)).replace("\\", "/")}
            try:
                with Image.open(path) as source:
                    entry.update(size=list(source.size), mode=source.mode,
                                 format=source.format)
                    rgba = source.convert("RGBA")
                    alpha = rgba.getchannel("A")
                    histogram = alpha.histogram()
                    pixels = rgba.width * rgba.height
                    entry.update(
                        transparent_percent=round(histogram[0] * 100 / pixels, 4),
                        tiny_alpha_pixels=sum(histogram[1:8]),
                        near_transparent_pixels=sum(histogram[1:30]),
                        low_alpha_30_120_pixels=sum(histogram[30:121]),
                        top_keepout_alpha_pixels=sum(alpha.crop((0, 0, 512, 90)).histogram()[30:]),
                        face_region_alpha_pixels=sum(alpha.crop((195, 190, 350, 290)).histogram()[30:]),
                        alpha_bbox=alpha.getbbox(),
                        alpha_ge8_bbox=alpha.point(lambda value: 255 if value >= 8 else 0).getbbox(),
                        alpha_extrema=list(alpha.getextrema()),
                        sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                        rgba_sha256=hashlib.sha256(rgba.tobytes()).hexdigest(),
                    )
                    entry["technical_pass"] = (source.size == (512, 512)
                                               and source.mode == "RGBA"
                                               and source.format == "PNG"
                                               and histogram[0] > 0
                                               and sum(histogram[8:]) > 0)
                    entry["warnings"] = []
                    if sum(histogram[1:8]):
                        entry["warnings"].append("Tiny alpha pixels present; inspect edges/noise")
                    if entry["face_region_alpha_pixels"] and not folder.name.startswith("06-"):
                        entry["warnings"].append("Opaque pixels inside face region; visual review required")
                    entry["visual_review_required"] = True
                    pixel_values = (rgba.get_flattened_data() if hasattr(rgba, 'get_flattened_data')
                                    else rgba.getdata())
                    entry["pale_semi_transparent_pixels"] = sum(
                        1 for r, g, b, a in pixel_values
                        if 30 <= a <= 150 and min(r, g, b) > 220)
                    if entry["pale_semi_transparent_pixels"] > 1024:
                        entry["warnings"].append("Broad pale semi-transparent residue; reject pending cleanup")
                        entry["technical_pass"] = False
                    if entry["top_keepout_alpha_pixels"]:
                        entry["warnings"].append("Pixels above valid accessory region; inspect ghost backdrop")
                        entry["technical_pass"] = False
                    if entry["low_alpha_30_120_pixels"] > 1000:
                        entry["warnings"].append("Large semi-transparent area; inspect ghost backdrop")
                    file_hashes.setdefault(entry["sha256"], []).append(entry["file"])
                    pixel_hashes.setdefault(entry["rgba_sha256"], []).append(entry["file"])
                    # Resizing is confined to this QA preview; original PNG stays unchanged.
                    overlay = rgba.resize(base.size, Image.Resampling.LANCZOS)
                    composite = Image.new("RGBA", base.size, (245, 245, 240, 255))
                    composite.alpha_composite(base)
                    composite.alpha_composite(overlay)
                    tile = Image.new("RGB", (256, 286), "white")
                    tile.paste(composite.convert("RGB").resize((256, 256), Image.Resampling.LANCZOS))
                    draw = ImageDraw.Draw(tile)
                    draw.text((7, 260), path.stem, fill="black")
                    tiles.append(tile)
            except Exception as error:
                entry.update(technical_pass=False, error=str(error))
            entries.append(entry)
        for page in range((len(tiles) + 9) // 10):
            page_tiles = tiles[page * 10:(page + 1) * 10]
            sheet = Image.new("RGB", (256 * 5, 286 * 2), (220, 220, 220))
            for index, tile in enumerate(page_tiles):
                sheet.paste(tile, ((index % 5) * 256, (index // 5) * 286))
            sheet.save(OUT / f"{folder.name}-contact-{page + 1:02d}.jpg", quality=94)
        report["categories"].append({"folder": folder.name, "count": len(entries),
                                     "count_pass": len(entries) >= 10, "assets": entries})
    report["duplicate_files"] = [names for names in file_hashes.values() if len(names) > 1]
    report["duplicate_pixels"] = [names for names in pixel_hashes.values() if len(names) > 1]
    report["total_assets"] = sum(category["count"] for category in report["categories"])
    report["technical_failures"] = sum(not asset["technical_pass"]
                                       for category in report["categories"]
                                       for asset in category["assets"])
    report["limitations"] = ["Technical checks do not establish visual alignment or meaningful variation.",
                              "Composites use the existing base template, not all five evolution levels."]
    (OUT / "qa-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({key: report[key] for key in ["total_assets", "technical_failures", "duplicate_files", "duplicate_pixels"]}))


if __name__ == "__main__":
    main()
