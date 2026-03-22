import os
from PIL import Image

def optimize_image(filepath, max_width=1200):
    try:
        with Image.open(filepath) as img:
            # Skip small files
            if os.path.getsize(filepath) < 150000:
                return

            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")

            # Resize if too large
            if img.width > max_width:
                ratio = max_width / img.width
                new_size = (max_width, int(img.height * ratio))
                img = img.resize(new_size, Image.Resampling.LANCZOS)
            
            # Save optimized
            img.save(filepath, optimize=True, quality=80)
            print(f"Optimized: {filepath}")
    except Exception as e:
        print(f"Error optimizing {filepath}: {e}")

for file in os.listdir('.'):
    if file.endswith(('.png', '.jpg', '.jpeg')):
        optimize_image(file)
