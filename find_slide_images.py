from pptx import Presentation
import os

prs = Presentation('For meeting with Aashita 24.3.2026.pptx')

for i, slide in enumerate(prs.slides):
    print(f"Slide {i+1}:")
    for shape in slide.shapes:
        if shape.shape_type == 13: # Picture
            print(f"  Picture: {shape.name}")
            try:
                # Get image blob
                image = shape.image
                print(f"    Size: len={len(image.blob)}, ext={image.ext}")
            except:
                pass
