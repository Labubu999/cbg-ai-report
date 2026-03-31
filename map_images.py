import zipfile
from xml.etree import ElementTree as ET

docx_path = r'e:\my ai\藏宝阁一组AI项目汇报.docx'

with zipfile.ZipFile(docx_path, 'r') as z:
    # Read relationships to map rId to image files
    rels_xml = z.read('word/_rels/document.xml.rels')
    rels_tree = ET.fromstring(rels_xml)
    rid_to_image = {}
    for rel in rels_tree:
        target = rel.get('Target', '')
        rid = rel.get('Id', '')
        if 'media' in target or 'image' in target:
            rid_to_image[rid] = target
    
    # Read document.xml to find image placements with surrounding text
    doc_xml = z.read('word/document.xml')
    root = ET.fromstring(doc_xml)
    
    # Define namespaces
    ns = {
        'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
        'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
        'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
        'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
        'pic': 'http://schemas.openxmlformats.org/drawingml/2006/picture',
    }
    
    # Get all paragraphs and track text + images
    body = root.find('.//w:body', ns)
    paragraphs = body.findall('.//w:p', ns)
    
    context_lines = []
    for p in paragraphs:
        # Get text of paragraph
        texts = p.findall('.//w:t', ns)
        text = ''.join(t.text or '' for t in texts)
        
        # Check for images in this paragraph
        blips = p.findall('.//a:blip', ns)
        for blip in blips:
            embed = blip.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed', '')
            if embed in rid_to_image:
                img_file = rid_to_image[embed]
                context_lines.append(f"[IMAGE: {img_file}] near text: '{text.strip()[:80]}'")
        
        if text.strip():
            context_lines.append(f"TEXT: {text.strip()[:100]}")
    
    # Print mapping
    print("=" * 80)
    print("IMAGE PLACEMENT MAP")
    print("=" * 80)
    img_count = 0
    for line in context_lines:
        if line.startswith('[IMAGE'):
            img_count += 1
            print(f"\n--- Image #{img_count} ---")
            print(line)
        elif img_count > 0 and line.startswith('TEXT:'):
            # Print a few lines of context after each image
            pass
    
    # Also print full flow for understanding
    print("\n\n" + "=" * 80)
    print("FULL DOCUMENT FLOW (text + image markers)")
    print("=" * 80)
    for line in context_lines:
        if '[IMAGE' in line or ('TEXT:' in line and len(line) > 6):
            print(line)
