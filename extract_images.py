import zipfile
import os
import shutil

docx_path = r'e:\my ai\藏宝阁一组AI项目汇报.docx'
output_dir = r'e:\my ai\ai-progress-report\images'

os.makedirs(output_dir, exist_ok=True)

with zipfile.ZipFile(docx_path, 'r') as z:
    media_files = [n for n in z.namelist() if 'media' in n.lower() or 'image' in n.lower()]
    print(f"Found {len(media_files)} media files:")
    for f in media_files:
        print(f"  {f}")
        # Extract to output dir with flat name
        filename = os.path.basename(f)
        with z.open(f) as src, open(os.path.join(output_dir, filename), 'wb') as dst:
            shutil.copyfileobj(src, dst)
    print(f"\nAll images extracted to {output_dir}")
