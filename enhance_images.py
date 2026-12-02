# -*- coding: utf-8 -*-
"""
enhance_images.py
Architectural Image Quality Enhancement Pipeline for IVY Architecture & Construction:
- Upscales lower-resolution extracted renders (<1280px longest edge) to 1360px using Lanczos resampling
- Applies gentle edge-aware unsharp masking and subtle tonal clarity without over-processing
- Generates high-quality WebP (q=90) and JPEG (q=92) assets
- Synchronizes all project images and WebP assets to public/images/projects/
"""

import os
import shutil
from PIL import Image, ImageEnhance, ImageFilter

BASE_DIR = r"C:\Users\lenovo LOQ\.gemini\antigravity\scratch\ivy-architecture-portfolio"
SRC_ROOT = os.path.join(BASE_DIR, "images", "projects")
PUB_ROOT = os.path.join(BASE_DIR, "public", "images", "projects")

TARGET_LONG_EDGE = 1360


def enhance_and_sync():
    upscaled_count = 0
    webp_count = 0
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

                if long_edge < 1280:
                    scale = TARGET_LONG_EDGE / float(long_edge)
                    new_w = int(round(w * scale))
                    new_h = int(round(h * scale))
                    enhanced = im_rgb.resize((new_w, new_h), Image.Resampling.LANCZOS)
                    enhanced = enhanced.filter(
                        ImageFilter.UnsharpMask(radius=1.1, percent=70, threshold=4)
                    )
                    enhanced = ImageEnhance.Contrast(enhanced).enhance(1.04)
                    enhanced = ImageEnhance.Color(enhanced).enhance(1.05)
                    enhanced = ImageEnhance.Sharpness(enhanced).enhance(1.05)

                    enhanced.save(src_path, "JPEG", quality=92, optimize=True, progressive=True)
                    enhanced.save(webp_path, "WEBP", quality=90, method=6)
                    upscaled_count += 1
                    webp_count += 1
                else:
                    # Keep native HD resolution crisp; ensure optimal WebP counterpart exists
                    im_rgb.save(webp_path, "WEBP", quality=90, method=6)
                    webp_count += 1

            # Sync both JPEG and WebP to public/images/projects/...
            shutil.copy2(src_path, os.path.join(pub_dir, fname))
            shutil.copy2(webp_path, os.path.join(pub_dir, webp_name))
            synced_count += 2

    print(
        f"Image enhancement complete: {upscaled_count} low-res renders upscaled/enhanced to {TARGET_LONG_EDGE}px, "
        f"{webp_count} WebP files generated, {synced_count} files synced to public/."
    )


if __name__ == "__main__":
    enhance_and_sync()
