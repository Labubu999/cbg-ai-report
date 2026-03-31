import zipfile, os, shutil

docx_path = r'e:\my ai\藏宝阁一组AI项目汇报.docx'
output_dir = r'e:\my ai\ai-progress-report\images'
os.makedirs(output_dir, exist_ok=True)

with zipfile.ZipFile(docx_path, 'r') as z:
    for name in z.namelist():
        if 'media/' in name.lower():
            filename = os.path.basename(name)
            dest = os.path.join(output_dir, filename)
            if not os.path.exists(dest):
                with z.open(name) as src, open(dest, 'wb') as dst:
                    shutil.copyfileobj(src, dst)
                print(f"Extracted: {filename}")
            else:
                print(f"Already exists: {filename}")

print("\nAll files in images dir:")
for f in sorted(os.listdir(output_dir)):
    print(f"  {f}")
