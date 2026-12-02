# -*- coding: utf-8 -*-
"""
enhance_images.py
Photorealistic Architectural Render Calibration Pipeline for IVY Architecture & Construction:
- Upscales lower-resolution extracted renders (<1280px longest edge) to 1360px using Lanczos resampling
- Applies natural architectural daylight film curve (highlight roll-off + rich neutral shadows)
- Tames overly saturated CGI greens/blues and adds subtle warm daylight balance for photorealistic clarity
- Applies light edge-preserving crispness without oversharpening halos
- Generates WebP (q=90) and JPEG (q=92) assets and syncs everything to public/images/projects/
"""

import os
import math
import shutil
from PIL import Image, ImageEnhance, ImageFilter

BASE_DIR = r"C:\Users\lenovo LOQ\.gemini\antigravity\scratch\ivy-architecture-portfolio"
SRC_ROOT = os.path.join(BASE_DIR, "images", "projects")
PUB_ROOT = os.path.join(BASE_DIR, "public", "images", "projects")

TARGET_LONG_EDGE = 1360


def build_photoreal_lut():
    """Build subtle architectural daylight tonal LUT (R, G, B channels concatenated for PIL point())."""
    r_lut = []
    g_lut = []
    b_lut = []
    for i in range(256):
        x = i / 255.0
        # Gentle photographic film S-curve + soft highlight roll-off to avoid blown CGI skies
        filmic = x - 0.035 * math.sin(2.0 * math.pi * x)
        # Subtle warm daylight shift in midtones (calms harsh cyan/blue CGI cast)
        mid_weight = math.sin(math.pi * x)
        r_val = min(255, max(0, int(round((filmic * 255.0) + 3.0 * mid_weight))))
        g_val = min(255, max(0, int(round((filmic * 255.0) + 1.0 * mid_weight))))
        b_val = min(255, max(0, int(round((filmic * 255.0) - 3.0 * mid_weight))))
        r_lut.append(r_val)
        g_lut.append(g_val)
        b_lut.append(b_val)
    return r_lut + g_lut + b_lut


PHOTOREAL_LUT = build_photoreal_lut()


def calibrate_photorealistic(im_rgb, is_upscaled=False):
    # 1. Subtle tonal film curve & warm daylight balance
    calibrated = im_rgb.point(PHOTOREAL_LUT)
    # 2. Restrained natural saturation (~0.90) to eliminate synthetic SketchUp/Lumion neon greens/blues
    calibrated = ImageEnhance.Color(calibrated).enhance(0.90)
    # 3. Clean micro-contrast balance
    calibrated = ImageEnhance.Contrast(calibrated).enhance(1.03)
    # 4. Light edge crispness (stronger only where upscaled from smaller source)
    if is_upscaled:
        calibrated = calibrated.filter(
            ImageFilter.UnsharpMask(radius=0.85, percent=45, threshold=4)
        )
    else:
        calibrated = calibrated.filter(
            ImageFilter.UnsharpMask(radius=0.7, percent=25, threshold=5)
        )
    return calibrated


def enhance_and_sync():
    upscaled_count = 0
    calibrated_count = 0
    synced_count = 0

    for root, _, files in os.walk(SRC_ROOT):
        rel = os.path.relpath(root, SRC_ROOT)
        pub_dir = os.path.join(PUB_ROOT, rel) if rel != "." else PUB_ROOT
        os.makedirs(pub_dir, exist_ok=True)

        for fname in sorted(files):
            if not fname.lower().endswith((".jpeg", ".jpg", ".png")):
                continue

            src_path = os.path.join(root, fname)
            base_name, _ = os.path.splitext(fname)
            webp_name = f"{base_name}.webp"
            webp_path = os.path.join(root, webp_name)

            with Image.open(src_path) as im:
                im_rgb = im.convert("RGB")
                w, h = im_rgb.size
                long_edge = max(w, h)
                needs_upscale = long_edge < 1280

                if needs_upscale:
                    scale = TARGET_LONG_EDGE / float(long_edge)
                    new_w = int(round(w * scale))
                    new_h = int(round(h * scale))
                    im_rgb = im_rgb.resize((new_w, new_h), Image.Resampling.LANCZOS)
                    upscaled_count += 1

                final_img = calibrate_photorealistic(im_rgb, is_upscaled=needs_upscale)
                final_img.save(src_path, "JPEG", quality=92, optimize=True, progressive=True)
                final_img.save(webp_path, "WEBP", quality=90, method=6)
                calibrated_count += 1

            shutil.copy2(src_path, os.path.join(pub_dir, fname))
            shutil.copy2(webp_path, os.path.join(pub_dir, webp_name))
            synced_count += 2

    print(
        f"Photorealistic calibration complete: {calibrated_count} renders calibrated "
        f"({upscaled_count} upscaled to {TARGET_LONG_EDGE}px), {synced_count} files synced to public/."
    )


if __name__ == "__main__":
    enhance_and_sync()
