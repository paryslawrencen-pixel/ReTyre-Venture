import sys, os, zipfile, shutil

pptx_path = r'For meeting with Aashita 24.3.2026.pptx'
out_dir = r'team_photos_raw'
os.makedirs(out_dir, exist_ok=True)

# PPTX is a zip file - extract all images from ppt/media/
with zipfile.ZipFile(pptx_path, 'r') as z:
    media_files = [f for f in z.namelist() if f.startswith('ppt/media/')]
    print(f"Found {len(media_files)} media files:")
    for mf in media_files:
        fname = os.path.basename(mf)
        out_path = os.path.join(out_dir, fname)
        with z.open(mf) as src, open(out_path, 'wb') as dst:
            dst.write(src.read())
        size = os.path.getsize(out_path)
        print(f"  {fname} ({size} bytes)")

print("Done.")
