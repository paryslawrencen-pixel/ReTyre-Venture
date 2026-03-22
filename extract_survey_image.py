from pptx import Presentation
import os

prs = Presentation('For meeting with Aashita 24.3.2026.pptx')

# Slide 9 (index 8) is the surveying slide.
slide = prs.slides[8]
count = 0
for i, shape in enumerate(slide.shapes):
    if hasattr(shape, "image"):
        image = shape.image
        ext = image.ext
        with open(f"surveying_slide9_{count}.{ext}", "wb") as f:
            f.write(image.blob)
        print(f"Saved surveying_slide9_{count}.{ext} (Size: {len(image.blob)}) from Slide 9")
        count += 1
