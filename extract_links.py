import collections
from pptx import Presentation

prs = Presentation('For meeting with Aashita 24.3.2026.pptx')
links = []

for slide in prs.slides:
    for shape in slide.shapes:
        if hasattr(shape, "text_frame"):
            for paragraph in shape.text_frame.paragraphs:
                for run in paragraph.runs:
                    link = run.hyperlink.address
                    if link:
                        links.append((run.text, link))

    # Also check shape hyperlinks (e.g., if a picture or whole textbox is a hyperlink)
    for shape in slide.shapes:
        if shape.click_action and shape.click_action.hyperlink and shape.click_action.hyperlink.address:
            links.append(("Shape link", shape.click_action.hyperlink.address))

for i, (text, url) in enumerate(links):
    print(f"Match {i}: text='{text}', url='{url}'")
