from pptx import Presentation
import os

prs = Presentation('For meeting with Aashita 24.3.2026.pptx')

os.makedirs("logo_recovery", exist_ok=True)
count = 0
for i, slide in enumerate(prs.slides):
    if i >= 3:
        break
    for shape in slide.shapes:
        if hasattr(shape, "image"):
            image = shape.image
            ext = image.ext
            with open(f"logo_recovery/img_{count}.{ext}", "wb") as f:
                f.write(image.blob)
            print(f"Saved img_{count}.{ext}")
            count += 1
