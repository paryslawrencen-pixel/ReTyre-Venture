import sys
sys.stdout.reconfigure(encoding='utf-8')

from pptx import Presentation

prs = Presentation(r'For meeting with Aashita 24.3.2026.pptx')

for i, slide in enumerate(prs.slides):
    print("=== SLIDE", i+1, "===")
    for shape in slide.shapes:
        if shape.has_text_frame:
            for para in shape.text_frame.paragraphs:
                text = para.text.strip()
                if text:
                    print(text)
    print()
