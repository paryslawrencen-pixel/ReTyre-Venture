import zipfile
import xml.etree.ElementTree as ET

def extract_text_from_docx(docx_path):
    text_content = []
    with zipfile.ZipFile(docx_path) as docx:
        xml_content = docx.read('word/document.xml')
        tree = ET.fromstring(xml_content)
        # XML namespace for Word
        ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        for paragraph in tree.findall('.//w:p', ns):
            para_text = ""
            for run in paragraph.findall('.//w:r', ns):
                for text in run.findall('.//w:t', ns):
                    if text.text:
                        para_text += text.text
            if para_text.strip():
                text_content.append(para_text)
    
    # Just printing paragraphs containing 'survey' or %
    for p in text_content:
        if 'survey' in p.lower() or '%' in p:
            print(p)

extract_text_from_docx('New Enterprise coursework final.docx')
